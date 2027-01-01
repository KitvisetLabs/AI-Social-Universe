import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_path_serialization_policy_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);assert old['expected']['strict']==1
    t=f['expected_policy']; counts=Counter(dict(known_policy=0,known_context=0,exact_envelope=0,exact_shape=0,strict=0))
    for a in f['cases']:
        _,p,c,e,*extra=a
        pp=type(p) is str and p==t['policy'];cc=type(c) is str and c==t['context'];ee=type(e) is str and e==t['envelope'];shape=not extra
        counts['known_policy']+=pp;counts['known_context']+=cc;counts['exact_envelope']+=ee;counts['exact_shape']+=shape;counts['strict']+=pp and cc and ee and shape
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
