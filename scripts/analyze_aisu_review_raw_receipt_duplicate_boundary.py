import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_raw_receipt_duplicate_boundary_fixture.json').read_text())
def reject_duplicate(pairs):
    x={}
    for k,v in pairs:
        if k in x:raise ValueError('duplicate')
        x[k]=v
    return x
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    expected={**f['expected_context'],'receipt_blob':f['prior_blob']}
    canonical=json.dumps(expected,separators=(',',':'))
    r=Counter(dict(cases=0,projection_exact=0,duplicate_denied=0,strict=0,held=0))
    def exact(x):
        return x.keys()==expected.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in expected.items())
    for c in f['cases']:
        x=dict(expected);raw=canonical
        if c=='duplicate-same':raw='{"schema":1,'+canonical[1:]
        elif c=='duplicate-good-last':raw='{"schema":7,'+canonical[1:]
        elif c=='duplicate-bad-last':raw=canonical[:-1]+',"schema":7}'
        elif c=='escaped-duplicate':raw='{"\\u0073chema":1,'+canonical[1:]
        elif c=='extra-field':x['claimed_consent']=True;raw=json.dumps(x)
        elif c=='missing':del x['purpose'];raw=json.dumps(x)
        elif c=='bool-schema':x['schema']=True;raw=json.dumps(x)
        elif c=='nested':x['purpose']={'purpose':x['purpose']};raw=json.dumps(x)
        elif c=='whitespace':raw=json.dumps(x,indent=2)
        projection=exact(json.loads(raw))
        duplicate=False
        try: strict=exact(json.loads(raw,object_pairs_hook=reject_duplicate))
        except ValueError:strict=False;duplicate=True
        r['cases']+=1;r['projection_exact']+=projection;r['duplicate_denied']+=duplicate;r['strict']+=strict;r['held']+=not strict
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
