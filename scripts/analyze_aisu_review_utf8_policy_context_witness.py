import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_utf8_policy_context_witness_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    prior=json.loads(b); allowed={(x['id'],x['version']) for x in prior['policies']}
    ctx=f['context']; target=(ctx['document'],ctx['revision'],ctx['purpose'])
    counts=Counter(dict(loose_policy=0,typed_policy=0,context_exact=0,strict=0))
    for p,v,d,r,u in f['cases']:
        loose=(p,v) in allowed; typed=loose and type(v) is int
        exact=(d,r,u)==target
        counts['loose_policy']+=loose; counts['typed_policy']+=typed; counts['context_exact']+=exact; counts['strict']+=typed and exact
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
