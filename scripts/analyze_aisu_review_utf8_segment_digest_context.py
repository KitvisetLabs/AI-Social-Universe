import json, hashlib
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
def load():
    return json.loads((ROOT/'research/architecture/aisu_review_utf8_segment_digest_context_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    prev=pin(f['prior_path'],f['prior_blob'])
    old=pin(prev['prior_path'],prev['prior_blob'])
    raw=old['cases'][0]['raw'].encode()
    def content(m):
        return [hashlib.sha256(raw[a:b]).hexdigest() for _,a,b in m]
    def bound(doc,rev,m):
        return [hashlib.sha256(json.dumps([doc,rev,i,label,a,b,d],ensure_ascii=False,separators=(',',':')).encode()).hexdigest() for i,((label,a,b),d) in enumerate(zip(m,content(m)))]
    ctx=f['declared_context']; expected=prev['expected_manifest']
    target=bound(ctx['document'],ctx['revision'],expected)
    r=Counter(dict(content_multiset=0,context_exact=0,ordered_bound_digests=0,strict=0))
    for c in f['cases']:
        m=c['segments']; context=(c['document'],c['revision'])==(ctx['document'],ctx['revision'])
        match=bound(c['document'],c['revision'],m)==target
        r['content_multiset']+=Counter(content(m))==Counter(content(expected))
        r['context_exact']+=context
        r['ordered_bound_digests']+=match
        r['strict']+=context and m==expected and match
    return dict(r)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
