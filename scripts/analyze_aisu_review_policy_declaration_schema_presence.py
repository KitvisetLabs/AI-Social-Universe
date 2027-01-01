import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_policy_declaration_schema_presence_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b); p,v,d,r,u=old['cases'][0]
    target=dict(policy=p,version=v,document=d,revision=r,purpose=u)
    counts=Counter(dict(projected_equal=0,exact_keys=0,typed_required=0,strict=0))
    for c in f['cases']:
        a=c['declaration']; project={k:a.get(k) for k in target}
        eq=project==target; keys=set(a)==set(target)
        typed=all(type(a.get(k)) is type(v) for k,v in target.items())
        counts['projected_equal']+=eq; counts['exact_keys']+=keys; counts['typed_required']+=typed; counts['strict']+=eq and keys and typed
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
