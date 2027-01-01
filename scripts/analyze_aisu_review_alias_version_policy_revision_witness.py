import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_alias_version_policy_revision_witness_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    p=json.loads(b);assert p['allowed_pairs']==f['allowed_pairs']
    expected={**f['expected_context'],'policy_blob':f['prior_blob']}
    r=Counter(dict(cases=0,pair_exact=0,scope_exact=0,strict=0,held=0))
    for c in f['cases']:
        x=dict(expected);alias='review-fixture';v=1
        if c=='declared-alias':alias='review-fixture-v1';v=2
        elif c=='wrong-policy-revision':x['policy_revision']='R330'
        elif c=='policy-schema-bool':x['policy_schema']=True
        elif c=='wrong-policy-blob':x['policy_blob']='0'*40
        elif c=='pair-unlisted':v=3
        elif c=='pair-bool':v=True
        elif c=='wrong-channel':x['channel']='main'
        elif c=='extra-field':x['policy_alias']='R331'
        elif c=='missing-policy-revision':del x['policy_revision']
        pair=type(alias) is str and type(v) is int and [alias,v] in p['allowed_pairs']
        scope=x.keys()==expected.keys() and all(type(x[k]) is type(z) and x[k]==z for k,z in expected.items())
        r['cases']+=1;r['pair_exact']+=pair;r['scope_exact']+=scope;r['strict']+=pair and scope;r['held']+=not(pair and scope)
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
