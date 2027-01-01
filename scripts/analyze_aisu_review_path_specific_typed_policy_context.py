import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_path_specific_typed_policy_context_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob']);p=pin(old['prior_path'],old['prior_blob']);q=pin(p['prior_path'],p['prior_blob']);r=pin(q['prior_path'],q['prior_blob'])
    target={'policy':r['expected_policy'],'context':{'version':1,'encoding':'utf-8','purpose':'documentary'}}
    counts=Counter(dict(projected_equal=0,exact_types=0,exact_keys=0,strict=0))
    for c in f['cases']:
        a=json.loads(json.dumps(target))
        if c=='policy-bool-version':a['policy']['version']=True
        elif c=='context-float-version':a['context']['version']=1.0
        elif c=='context-string-version':a['context']['version']='1'
        elif c=='swap-encoding':a['context']['encoding']='UTF-8'
        elif c=='unknown-context-key':a['context']['extra']=None
        elif c=='missing-purpose':del a['context']['purpose']
        typed=all(type(a[p].get(k)) is type(v) for p,part in target.items() for k,v in part.items())
        keys=all(set(a[p])==set(part) for p,part in target.items())
        equal=all({k:a[p].get(k) for k in part}==part for p,part in target.items())
        counts['projected_equal']+=equal;counts['exact_types']+=typed;counts['exact_keys']+=keys;counts['strict']+=equal and typed and keys
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
