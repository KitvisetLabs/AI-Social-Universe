import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_typed_witness_source_kind_revision_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected'],'source_blob':f['prior_blob']}
    r=Counter(dict(cases=0,raw_exact=0,scope_exact=0,intersection=0,held=0))
    for c in f['cases']:
        x=dict(expected);raw=b
        if c=='kind-alias':x['source_kind']='Fixture'
        elif c=='kind-null':x['source_kind']=None
        elif c=='revision-alias':x['revision']='r328'
        elif c=='revision-number':x['revision']=328
        elif c=='version-bool':x['version']=True
        elif c=='extra-key':x['alternate_kind']='fixture'
        elif c=='bytes-mutated':raw=b+b' '
        elif c=='missing-kind':del x['source_kind']
        elif c=='source-different':x['source_blob']='0'*40
        d=raw==b;m=x.keys()==expected.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in expected.items())
        r['cases']+=1;r['raw_exact']+=d;r['scope_exact']+=m;r['intersection']+=d and m;r['held']+=not(d and m)
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['counts'];print(r)
