import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_framed_digest_witness_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob']);p=pin(old['prior_path'],old['prior_blob']);q=pin(p['prior_path'],p['prior_blob'])
    source=q['expected_source'];target=[source['revision'],source['version'],source['channel'],p['prior_blob']];raw=json.dumps(target,separators=(',',':')).encode();header=old['declared_frame']
    expected=hashlib.sha256(raw).hexdigest()
    counts=Counter(dict(self_digest=0,independent_digest=0,header_exact=0,length_exact=0,strict=0))
    for c in f['cases']:
        a=raw;h=dict(header);offset=0
        if c=='whitespace':a=json.dumps(target,indent=2).encode()
        elif c=='reordered':a=json.dumps(list(reversed(target)),separators=(',',':')).encode()
        elif c=='wrong-source':a=json.dumps(target[:3]+['0'*40],separators=(',',':')).encode()
        elif c=='version-bool':h['version']=True
        elif c=='length-mismatch':offset=1
        claim=hashlib.sha256(a).hexdigest() if c!='wrong-declared-digest' else '0'*64
        own=claim==hashlib.sha256(a).hexdigest();independent=claim==expected and a==raw
        exact=h==header and all(type(h[k]) is type(v) for k,v in header.items());length=len(a)+offset==len(raw)
        counts['self_digest']+=own;counts['independent_digest']+=independent;counts['header_exact']+=exact;counts['length_exact']+=length;counts['strict']+=own and independent and exact and length
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
