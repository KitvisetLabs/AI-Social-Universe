import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_utf8_sibling_key_scope_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    target=json.loads(json.loads(b)['cases'][0]['raw'])
    counts=Counter(dict(global_unique=0,local_unique=0,lastwins_equal=0,strict=0))
    for c in f['cases']:
        seen=[]
        def collect(pairs):
            seen.extend(k for k,v in pairs)
            return dict(pairs)
        def local(pairs):
            d={}
            for k,v in pairs:
                if k in d:raise ValueError('duplicate within local object')
                d[k]=v
            return d
        loose=json.loads(c['raw'],object_pairs_hook=collect)
        counts['global_unique']+=len(seen)==len(set(seen))
        counts['lastwins_equal']+=loose==target
        try: exact=json.loads(c['raw'],object_pairs_hook=local)
        except ValueError: continue
        counts['local_unique']+=1; counts['strict']+=exact==target
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
