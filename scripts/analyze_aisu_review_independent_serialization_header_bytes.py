import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_serialization_header_bytes_fixture.json').read_text())
def reject_duplicate(pairs):
    x={}
    for k,v in pairs:
        if k in x:raise ValueError('duplicate')
        x[k]=v
    return x
def exact(x,y):
    return type(x) is dict and x.keys()==y.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in y.items())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    prior=json.loads(body);header=f['serialization'];assert exact(header,prior['serialization'])
    canonical=json.dumps(header,separators=(',',':')).encode()
    r=Counter(dict(cases=0,header_projection=0,header_duplicate_free=0,header_raw_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        h=dict(header);raw=canonical;b=body
        if c=='header-whitespace':raw=json.dumps(h,indent=2).encode()
        elif c=='header-reordered':raw=json.dumps(dict(reversed(list(h.items()))),separators=(',',':')).encode()
        elif c=='header-duplicate-same':raw=b'{"version":1,'+canonical[1:]
        elif c=='header-good-last':raw=b'{"version":7,'+canonical[1:]
        elif c=='header-bool':h['version']=True;raw=json.dumps(h).encode()
        elif c=='header-extra':h['claimed_consent']=True;raw=json.dumps(h).encode()
        elif c=='header-missing':del h['profile'];raw=json.dumps(h).encode()
        elif c=='header-wrong-profile':h['profile']='compact-sorted-v1';raw=json.dumps(h).encode()
        elif c=='body-mutated':b=body+b' '
        project=exact(json.loads(raw),header)
        try: parsed=exact(json.loads(raw,object_pairs_hook=reject_duplicate),header)
        except ValueError:parsed=False
        d=raw==canonical;m=b==body;valid=parsed and d and m
        r['cases']+=1;r['header_projection']+=project;r['header_duplicate_free']+=parsed;r['header_raw_exact']+=d;r['body_exact']+=m;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
