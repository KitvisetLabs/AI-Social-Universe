import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_nested_receipt_raw_projection_comparator_fixture.json').read_text())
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
    canonical=json.dumps(expected,separators=(',',':'))
    r=Counter(dict(cases=0,projection_exact=0,duplicate_denied=0,strict_projection=0,raw_exact=0,held=0))
    for c in f['cases']:
        x=json.loads(canonical);raw=canonical
        if c=='whitespace':raw=json.dumps(x,indent=2)
        elif c=='reordered-top':raw=json.dumps(dict(reversed(list(x.items()))),separators=(',',':'))
        elif c=='reordered-policy':x['policy']=dict(reversed(list(x['policy'].items())));raw=json.dumps(x,separators=(',',':'))
        elif c=='escaped-schema':raw=canonical.replace('"policy":{"schema":1','"policy":{"\\u0073chema":1')
        elif c=='duplicate-same':raw=canonical.replace('"receipt":{"schema":2','"receipt":{"schema":2,"schema":2')
        elif c=='alias-schema':x['policy']['Schema']=x['policy'].pop('schema');raw=json.dumps(x)
        elif c=='bool-schema':x['policy']['schema']=True;raw=json.dumps(x)
        elif c=='swapped':x['policy'],x['receipt']=x['receipt'],x['policy'];raw=json.dumps(x)
        elif c=='wrong-blob':x['receipt_blob']='0'*40;raw=json.dumps(x)
        projection=exact(json.loads(raw),expected);duplicate=False
        try: strict=exact(json.loads(raw,object_pairs_hook=reject_duplicate),expected)
        except ValueError:strict=False;duplicate=True
        raw_exact=raw.encode()==canonical.encode()
        r['cases']+=1;r['projection_exact']+=projection;r['duplicate_denied']+=duplicate;r['strict_projection']+=strict;r['raw_exact']+=raw_exact;r['held']+=not(strict and raw_exact)
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
