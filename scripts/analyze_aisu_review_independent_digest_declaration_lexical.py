import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_digest_declaration_lexical_fixture.json').read_text())
def reject_duplicate(pairs):
    x={}
    for k,v in pairs:
        if k in x:raise ValueError('duplicate')
        x[k]=v
    return x
def exact(x,y):return type(x) is dict and x.keys()==y.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in y.items())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    expected=f['expected_declaration'];assert exact(expected,json.loads(body)['expected_declaration'])
    canonical=json.dumps(expected,separators=(',',':')).encode()
    r=Counter(dict(cases=0,projection_exact=0,duplicate_free_exact=0,raw_declaration_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        x=dict(expected);raw=canonical;b=body
        if c=='whitespace':raw=json.dumps(x,indent=2).encode()
        elif c=='reordered':raw=json.dumps(dict(reversed(list(x.items()))),separators=(',',':')).encode()
        elif c=='escaped-key':raw=canonical.replace(b'"algorithm"',b'"\\u0061lgorithm"')
        elif c=='duplicate-same':raw=b'{"algorithm":"sha256",'+canonical[1:]
        elif c=='duplicate-good-last':raw=b'{"algorithm":"sha512",'+canonical[1:]
        elif c=='wrong-algorithm':x['algorithm']='sha512';raw=json.dumps(x).encode()
        elif c=='bool-version':x['version']=True;raw=json.dumps(x).encode()
        elif c=='missing':del x['serialization'];raw=json.dumps(x).encode()
        elif c=='body-mutated':b=body+b' '
        projection=exact(json.loads(raw),expected)
        try: strict=exact(json.loads(raw,object_pairs_hook=reject_duplicate),expected)
        except ValueError:strict=False
        d=raw==canonical;m=b==body;valid=strict and d and m
        r['cases']+=1;r['projection_exact']+=projection;r['duplicate_free_exact']+=strict;r['raw_declaration_exact']+=d;r['body_exact']+=m;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
