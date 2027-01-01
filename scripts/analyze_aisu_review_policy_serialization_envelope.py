import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_policy_serialization_envelope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(); assert actual==f['prior_blob']
    prior=json.loads(b); raw={c['id']:c['raw'].encode() for c in prior['cases']}
    target=raw['canonical']; digest=hashlib.sha256(target).hexdigest(); header=f['expected_envelope']
    counts=Counter(dict(typed_header=0,source_pin=0,self_length=0,raw_equal=0,strict=0))
    for cid,fmt,v,alg,src,key,offset in f['cases']:
        data=raw[key]; declared_length=len(data)+offset
        typed=(fmt,v,alg)==(header['serialization'],header['version'],header['digest_algorithm']) and type(v) is int
        source=src==actual; length=declared_length==len(data)
        exact=hashlib.sha256(data).hexdigest()==digest and data==target
        counts['typed_header']+=typed;counts['source_pin']+=source;counts['self_length']+=length;counts['raw_equal']+=exact
        counts['strict']+=typed and source and length and exact
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
