import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_path_local_raw_order_boundary_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    p=pin(f['prior_path'],f['prior_blob'])
    for _ in range(4): p=pin(p['prior_path'],p['prior_blob'])
    target={'policy':p['expected_policy'],'context':{'version':1,'encoding':'utf-8','purpose':'documentary'}}
    compact=lambda a:json.dumps(a,separators=(',',':'))
    raw=compact(target); counts=Counter(dict(decoded_equal=0,typed_equal=0,policy_raw_equal=0,context_raw_equal=0,whole_raw_equal=0,strict=0))
    for c in f['cases']:
        a=json.loads(raw)
        if c=='policy-reversed':a['policy']=dict(reversed(list(a['policy'].items())))
        elif c=='context-reversed':a['context']=dict(reversed(list(a['context'].items())))
        elif c=='top-reversed':a=dict(reversed(list(a.items())))
        elif c=='policy-bool':a['policy']['version']=True
        elif c=='context-float':a['context']['version']=1.0
        out=json.dumps(a,indent=2) if c=='whitespace' else compact(a)
        decoded=json.loads(out)==target
        typed=all(type(a[p].get(k)) is type(v) for p,part in target.items() for k,v in part.items())
        policy=compact(a['policy'])==compact(target['policy']);context=compact(a['context'])==compact(target['context']);whole=out==raw
        counts['decoded_equal']+=decoded;counts['typed_equal']+=typed;counts['policy_raw_equal']+=policy;counts['context_raw_equal']+=context;counts['whole_raw_equal']+=whole;counts['strict']+=decoded and typed and policy and context and whole
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
