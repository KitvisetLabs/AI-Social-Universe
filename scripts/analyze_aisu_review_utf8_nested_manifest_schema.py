import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load(): return json.loads((ROOT/'research/architecture/aisu_review_utf8_nested_manifest_schema_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b)['cases'][0]
    def project(m): return dict(document=m['document'],revision=m['revision'],segments=[[s.get('index'),s.get('label'),s['range'].get('start'),s['range'].get('end')] for s in m['segments']])
    target={k:old[k] for k in ('document','revision','segments')}
    counts=Counter(dict(projection_match=0,field_sets_exact=0,strict=0))
    for c in f['cases']:
        m=c['manifest']; p=project(m)
        exact=set(m)=={'document','revision','segments'} and all(set(s)=={'index','label','range'} and set(s['range'])=={'start','end'} for s in m['segments'])
        match=p==target
        counts['projection_match']+=match; counts['field_sets_exact']+=exact
        counts['strict']+=exact and match and all(type(i) is int and type(a) is int and type(b) is int for i,_,a,b in p['segments'])
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
