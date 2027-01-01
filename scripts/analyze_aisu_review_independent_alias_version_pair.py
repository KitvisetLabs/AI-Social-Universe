import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_alias_version_pair_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'source_blob':f['prior_blob']}
    r=Counter(dict(cases=0,pair_exact=0,context_exact=0,strict=0,held=0))
    for c,alias,v in f['cases']:
        x=dict(expected)
        if c=='wrong-channel':x['channel']='main'
        if c=='wrong-blob':x['source_blob']='0'*40
        p=type(alias) is str and type(v) is int and [alias,v] in f['allowed_pairs']
        m=x.keys()==expected.keys() and all(type(x[k]) is type(z) and x[k]==z for k,z in expected.items())
        r['cases']+=1;r['pair_exact']+=p;r['context_exact']+=m;r['strict']+=p and m;r['held']+=not(p and m)
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
