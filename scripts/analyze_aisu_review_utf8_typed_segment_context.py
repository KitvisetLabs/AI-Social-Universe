import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load(): return json.loads((ROOT/'research/architecture/aisu_review_utf8_typed_segment_context_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b); ctx=old['declared_context']
    target=[[i,*r] for i,r in enumerate(old['cases'][0]['segments'])]
    def typed(a):
        return all(type(i) is int and type(label) is str and type(lo) is int and type(hi) is int for i,label,lo,hi in a)
    def coerce(a):
        return [[int(i),label,int(float(lo)),int(hi)] for i,label,lo,hi in a]
    counts=Counter(dict(numeric_coercion_equal=0,typed=0,exact=0,strict=0))
    for c in f['cases']:
        a=c['segments']; context=(c['document'],c['revision'])==(ctx['document'],ctx['revision'])
        counts['numeric_coercion_equal']+=context and coerce(a)==target
        counts['typed']+=typed(a)
        exact=context and json.dumps(a)==json.dumps(target)
        counts['exact']+=exact
        counts['strict']+=exact and typed(a)
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
