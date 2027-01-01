import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_policy_digest_field_schema_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob'])
    prior=pin(old['prior_path'],old['prior_blob']); raw=prior['cases'][0]['raw'].encode()
    target={**old['expected_envelope'],'source_blob':old['prior_blob'],'length':len(raw),'digest':hashlib.sha256(raw).hexdigest()}
    counts=Counter(dict(exact_keys=0,digest_exact=0,typed_fields=0,strict=0))
    for case in f['cases']:
        a=dict(target)
        if case=='digest-uppercase': a['digest']=a['digest'].upper()
        elif case=='wrong-digest': a['digest']='0'*64
        elif case=='digest-list': a['digest']=[a['digest']]
        elif case=='missing-digest': del a['digest']
        elif case=='null-digest': a['digest']=None
        elif case=='extra-field': a['extra']=None
        elif case=='bool-version': a['version']=True
        keys=set(a)==set(target); digest=a.get('digest')==target['digest']
        types=all(type(a.get(k)) is type(v) for k,v in target.items())
        counts['exact_keys']+=keys;counts['digest_exact']+=digest;counts['typed_fields']+=types
        counts['strict']+=keys and digest and types and a==target
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
