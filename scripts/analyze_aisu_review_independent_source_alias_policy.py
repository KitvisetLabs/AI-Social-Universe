import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_source_alias_policy_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'source_blob':f['prior_blob']}
    r=Counter(dict(cases=0,alias_allowed=0,typed_scope=0,strict=0,held=0))
    for c in f['cases']:
        x=dict(expected);raw=b
        if c=='declared-alias':x['source_id']='review-fixture-v1'
        elif c=='case-alias':x['source_id']='Review-fixture'
        elif c=='unlisted':x['source_id']='other'
        elif c=='kind-alias':x['source_kind']='Fixture'
        elif c=='policy-bool':x['policy_version']=True
        elif c=='policy-missing':del x['policy_version']
        elif c=='raw-mutated':raw=b+b' '
        elif c=='blob-alias':x['source_blob']='0'*40
        elif c=='extra-key':x['alias']='review-fixture'
        identity=x.pop('source_id',None);ex={k:v for k,v in expected.items() if k!='source_id'}
        allowed=type(identity) is str and f['allowed_aliases'].get(identity)==expected['source_id']
        m=x.keys()==ex.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in ex.items())
        good=allowed and m and raw==b
        r['cases']+=1;r['alias_allowed']+=allowed;r['typed_scope']+=m;r['strict']+=good;r['held']+=not good
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
