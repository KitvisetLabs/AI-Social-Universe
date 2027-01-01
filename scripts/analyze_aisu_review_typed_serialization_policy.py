import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_typed_serialization_policy_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b);assert old['expected']['strict']==1
    target=f['expected_policy']; counts=Counter(dict(loosely_equal=0,exact_types=0,strict=0))
    for _,n,v,e,a in f['cases']:
        row=dict(name=n,version=v,encoding=e,allow_extra=a)
        equal=row==target; typed=all(type(row[k]) is type(value) for k,value in target.items())
        counts['loosely_equal']+=equal;counts['exact_types']+=typed;counts['strict']+=equal and typed and set(row)==set(target)
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
