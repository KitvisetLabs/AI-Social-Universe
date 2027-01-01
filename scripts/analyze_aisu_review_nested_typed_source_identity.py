import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_nested_typed_source_identity_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert actual==f['prior_blob']
    assert json.loads(b)['expected']['strict']==1
    target={**f['expected_source'],'blob':actual};counts=Counter(dict(projected_equal=0,exact_types=0,exact_keys=0,strict=0))
    for c in f['cases']:
        a=dict(target)
        if c=='bool-version':a['version']=True
        elif c=='float-version':a['version']=1.0
        elif c=='string-version':a['version']='1'
        elif c=='revision-alias':a['revision']='r322'
        elif c=='channel-alias':a['channel']='Review'
        elif c=='missing-channel':del a['channel']
        elif c=='extra-key':a['extra']=None
        eq={k:a.get(k) for k in target}==target; types=all(type(a.get(k)) is type(v) for k,v in target.items()); keys=set(a)==set(target)
        counts['projected_equal']+=eq;counts['exact_types']+=types;counts['exact_keys']+=keys;counts['strict']+=eq and types and keys
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
