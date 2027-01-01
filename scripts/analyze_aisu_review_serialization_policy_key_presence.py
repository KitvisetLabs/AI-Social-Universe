import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_serialization_policy_key_presence_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    target=json.loads(b)['expected_policy']; counts=Counter(dict(projected_equal=0,exact_keys=0,typed_required=0,strict=0))
    for c in f['cases']:
        a=dict(target)
        if c=='extra-null':a['unknown']=None
        elif c=='missing-flag':del a['allow_extra']
        elif c=='null-flag':a['allow_extra']=None
        elif c=='bool-version':a['version']=True
        elif c=='integer-flag':a['allow_extra']=0
        elif c=='alias-key':a['Allow_extra']=a.pop('allow_extra')
        equal={k:a.get(k) for k in target}==target; keys=set(a)==set(target)
        typed=all(type(a.get(k)) is type(v) for k,v in target.items())
        counts['projected_equal']+=equal;counts['exact_keys']+=keys;counts['typed_required']+=typed;counts['strict']+=equal and keys and typed
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
