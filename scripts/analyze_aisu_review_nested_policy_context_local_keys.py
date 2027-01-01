import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_nested_policy_context_local_keys_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob']);e=pin(old['prior_path'],old['prior_blob']); target_policy=pin(e['prior_path'],e['prior_blob'])['expected_policy']
    target={'policy':target_policy,'context':{'version':1,'encoding':'utf-8','purpose':'documentary'}};base=json.dumps(target,separators=(',',':'))
    counts=Counter(dict(global_unique=0,local_unique=0,lastwins_equal=0,strict=0))
    for c in f['cases']:
        raw=base
        if c=='escaped-single-context':raw=raw.replace('"context":{"version":1','"context":{"ver\\u0073ion":1')
        elif c=='duplicate-policy':raw=raw.replace('"policy":{"name":','"policy":{"version":1,"name":')
        elif c=='duplicate-context':raw=raw.replace('"context":{"version":1','"context":{"version":2,"version":1')
        elif c=='escaped-duplicate-context':raw=raw.replace('"context":{"version":1','"context":{"version":1,"ver\\u0073ion":1')
        elif c=='context-alias':raw=raw.replace('"context":{"version":1','"context":{"Version":1')
        elif c=='extra-key':raw=raw.replace('"context":{"version":1','"context":{"extra":null,"version":1')
        seen=[]
        def collect(pairs):
            seen.extend(k for k,v in pairs);return dict(pairs)
        def local(pairs):
            d={}
            for k,v in pairs:
                if k in d:raise ValueError('duplicate')
                d[k]=v
            return d
        a=json.loads(raw,object_pairs_hook=collect);counts['global_unique']+=len(seen)==len(set(seen));counts['lastwins_equal']+=a==target
        try:b=json.loads(raw,object_pairs_hook=local)
        except ValueError:continue
        counts['local_unique']+=1;counts['strict']+=b==target
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
