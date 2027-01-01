import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_receipt_serialization_declaration_fixture.json').read_text())
def reject_duplicate(pairs):
    x={}
    for k,v in pairs:
        if k in x:raise ValueError('duplicate')
        x[k]=v
    return x
def exact(x,y):
    if type(x) is not type(y):return False
    if isinstance(y,dict):return x.keys()==y.keys() and all(exact(x[k],v) for k,v in y.items())
    return x==y
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'receipt_blob':f['prior_blob']}
    header=f['serialization'];assert header=={'profile':'compact-insertion-v1','version':1} and type(header['version']) is int
    canonical=json.dumps(expected,separators=(',',':'))
    r=Counter(dict(cases=0,projection_exact=0,duplicate_free_projection=0,raw_exact=0,header_exact=0,strict=0,held=0))
    for c in f['cases']:
        x=json.loads(canonical);h=dict(header);raw=canonical
        if c in ('sorted-bytes','sorted-self-header'):raw=json.dumps(x,sort_keys=True,separators=(',',':'))
        if c=='sorted-self-header':h['profile']='compact-sorted-v1'
        elif c=='pretty':raw=json.dumps(x,indent=2)
        elif c=='trailing-newline':raw=canonical+'\n'
        elif c=='profile-bool':h['version']=True
        elif c=='profile-unknown':h['profile']='unknown'
        elif c=='duplicate-same':raw=canonical.replace('"receipt":{"schema":2','"receipt":{"schema":2,"schema":2')
        elif c=='wrong-schema':x['policy']['schema']=3;raw=json.dumps(x,separators=(',',':'))
        elif c=='wrong-blob':x['receipt_blob']='0'*40;raw=json.dumps(x,separators=(',',':'))
        projection=exact(json.loads(raw),expected)
        try: parsed=exact(json.loads(raw,object_pairs_hook=reject_duplicate),expected)
        except ValueError:parsed=False
        d=raw.encode()==canonical.encode();m=exact(h,header);valid=parsed and d and m
        r['cases']+=1;r['projection_exact']+=projection;r['duplicate_free_projection']+=parsed;r['raw_exact']+=d;r['header_exact']+=m;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
