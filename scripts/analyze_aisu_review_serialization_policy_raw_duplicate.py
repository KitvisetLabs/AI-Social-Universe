import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_serialization_policy_raw_duplicate_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob']); target=pin(old['prior_path'],old['prior_blob'])['expected_policy']; base=json.dumps(target,separators=(',',':'))
    counts=Counter(dict(lastwins_projection=0,recursive_unique=0,strict=0))
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate')
            d[k]=v
        return d
    for c in f['cases']:
        raw=base
        if c=='same-version':raw=raw.replace('"version":1','"version":1,"version":1')
        elif c=='conflicting-version':raw=raw.replace('"version":1','"version":2,"version":1')
        elif c=='escaped-version':raw=raw.replace('"version":1','"version":1,"ver\\u0073ion":1')
        elif c=='duplicate-flag':raw=raw.replace('"allow_extra":false','"allow_extra":true,"allow_extra":false')
        elif c=='extra-key':raw=raw.replace('"allow_extra":false','"allow_extra":false,"extra":null')
        elif c=='float-version':raw=raw.replace('"version":1','"version":1.0')
        a=json.loads(raw);counts['lastwins_projection']+={k:a.get(k) for k in target}==target
        try: b=json.loads(raw,object_pairs_hook=unique)
        except ValueError: continue
        counts['recursive_unique']+=1;counts['strict']+=b==target and all(type(b[k]) is type(v) for k,v in target.items())
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
