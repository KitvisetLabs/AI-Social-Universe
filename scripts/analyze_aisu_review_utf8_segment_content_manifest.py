import json, hashlib
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
def load():
    return json.loads((ROOT/'research/architecture/aisu_review_utf8_segment_content_manifest_fixture.json').read_text())
def run(f):
    prior=(ROOT/f['prior_path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(prior)).encode()+b'\0'+prior).hexdigest()==f['prior_blob']
    old=json.loads(prior)
    raw=old['cases'][0]['raw'].encode()
    expected=f['expected_manifest']
    assert [[a,b] for _,a,b in expected]==old['expected_ranges']
    def hashes(m):
        return [hashlib.sha256(raw[a:b]).hexdigest() for _,a,b in m]
    target=hashes(expected)
    r=Counter(dict(content_multiset=0,ordered_content=0,label_set=0,strict=0))
    for case in f['cases']:
        m=case['manifest']
        h=hashes(m)
        r['content_multiset']+=Counter(h)==Counter(target)
        r['ordered_content']+=h==target
        r['label_set']+=Counter(x[0] for x in m)==Counter(x[0] for x in expected)
        r['strict']+=m==expected and h==target
    return dict(r)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
