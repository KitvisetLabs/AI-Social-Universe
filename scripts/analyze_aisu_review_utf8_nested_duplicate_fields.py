import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_utf8_nested_duplicate_fields_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    target=json.loads(b)['cases'][0]['manifest']
    def unique(pairs):
        result={}
        for k,v in pairs:
            if k in result: raise ValueError('duplicate decoded key')
            result[k]=v
        return result
    counts=Counter(dict(lastwins_equal=0,recursive_unique=0,strict=0))
    for c in f['cases']:
        loose=json.loads(c['raw']); counts['lastwins_equal']+=loose==target
        try:
            exact=json.loads(c['raw'],object_pairs_hook=unique)
        except ValueError:
            continue
        counts['recursive_unique']+=1
        counts['strict']+=exact==target
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
