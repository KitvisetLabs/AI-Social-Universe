import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_nested_policy_source_witness_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert actual==f['prior_blob']
    p=json.loads(b)['expected_policy'];target={'policies':p,'source':{'blob':actual,'revision':'R321'}}
    counts=Counter(dict(policy_projection=0,source_pin=0,exact_keys=0,strict=0))
    for c in f['cases']:
        a=json.loads(json.dumps(target))
        if c=='swap-policy-context':a['policies']['policy'],a['policies']['context']=a['policies']['context'],a['policies']['policy']
        elif c=='case-alias':a['policies']['context']='Decoded-exact'
        elif c=='source-uppercase':a['source']['blob']=actual.upper()
        elif c=='wrong-source':a['source']['blob']='0'*40
        elif c=='unknown-nested-key':a['policies']['extra']=None
        elif c=='missing-policy':del a['policies']['policy']
        match={k:a['policies'].get(k) for k in p}==p
        source=a['source']==target['source']
        keys=set(a)==set(target) and set(a['policies'])==set(p) and set(a['source'])==set(target['source'])
        counts['policy_projection']+=match;counts['source_pin']+=source;counts['exact_keys']+=keys;counts['strict']+=match and source and keys
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
