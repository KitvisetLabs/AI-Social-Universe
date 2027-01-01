import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_policy_receipt_field_set_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'receipt_blob':f['prior_blob']}
    r=Counter(dict(cases=0,bytes_exact=0,field_set_exact=0,typed_context_exact=0,strict=0,held=0))
    for c in f['cases']:
        x=dict(expected);raw=b
        if c=='extra-field':x['alias']='R332'
        elif c=='missing-field':del x['source_kind']
        elif c=='null-field':x['source_kind']=None
        elif c=='alias-key':x['revision']=x.pop('policy_revision')
        elif c=='wrong-blob':x['receipt_blob']='0'*40
        elif c=='bool-schema':x['receipt_schema']=True
        elif c=='raw-mutation':raw=b+b' '
        elif c=='revision-alias':x['policy_revision']='r332'
        elif c=='context-missing':x={}
        d=raw==b;k=x.keys()==expected.keys();m=k and all(type(x[q]) is type(v) and x[q]==v for q,v in expected.items())
        r['cases']+=1;r['bytes_exact']+=d;r['field_set_exact']+=k;r['typed_context_exact']+=m;r['strict']+=d and m;r['held']+=not(d and m)
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
