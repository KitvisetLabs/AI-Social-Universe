import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_typed_witness_intersection_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    digest=hashlib.sha256(b).hexdigest();context={**f['expected_context'],'source_blob':f['prior_blob']}
    r=Counter(dict(cases=0,content_digest=0,context_exact=0,intersection=0,held=0))
    for c in f['cases']:
        x=dict(context);raw=b;claim=digest
        if c in ('content-mutation','both-mutation'):raw=b+b' ';claim=hashlib.sha256(raw).hexdigest()
        if c in ('context-alias','both-mutation'): x['channel']='main'
        if c=='bool-version':x['version']=True
        if c=='null-revision':x['revision']=None
        if c=='wrong-digest-type':claim=[digest]
        if c=='digest-only':x={}
        if c=='context-only':claim=None
        d=type(claim) is str and claim==digest and hashlib.sha256(raw).hexdigest()==digest
        m=x.keys()==context.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in context.items())
        r['cases']+=1;r['content_digest']+=d;r['context_exact']+=m;r['intersection']+=d and m;r['held']+=not(d and m)
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
