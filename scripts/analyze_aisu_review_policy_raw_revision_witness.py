import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_policy_raw_revision_witness_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(); assert actual==f['prior_blob']
    prior=json.loads(b)['cases'][0]['declaration']
    exact_raw=json.dumps(prior,separators=(',',':'),ensure_ascii=False).encode()
    witness=hashlib.sha256(exact_raw).hexdigest()
    counts=Counter(dict(decoded_equal=0,raw_equal=0,source_pin=0,strict=0))
    for c in f['cases']:
        raw=c['raw'].encode(); decoded=json.loads(raw)==prior
        same=hashlib.sha256(raw).hexdigest()==witness and raw==exact_raw
        pin=c['source_blob']==actual
        counts['decoded_equal']+=decoded;counts['raw_equal']+=same;counts['source_pin']+=pin;counts['strict']+=decoded and same and pin
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
