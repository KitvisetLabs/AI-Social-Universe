import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_utf8_lexical_policy_declaration_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    old=json.loads(b); raw={c['id']:c['raw'] for c in old['cases']}; target=raw['canonical']
    allowed={(p['id'],p['version']) for p in f['policies']}
    def local(pairs):
        d={}
        for k,v in pairs:
            if k in d:raise ValueError('duplicate')
            d[k]=v
        return d
    counts=Counter(dict(policy_known=0,loose_policy_known=0,accepted=0,raw_accepted=0,decoded_accepted=0))
    for policy,v,c in f['cases']:
        loose=(policy,v) in allowed; known=loose and type(v) is int
        counts['loose_policy_known']+=loose; counts['policy_known']+=known
        if not known: continue
        try:
            match=raw[c]==target if policy=='raw-exact' else json.loads(raw[c],object_pairs_hook=local)==json.loads(target,object_pairs_hook=local)
        except ValueError: match=False
        counts['accepted']+=match
        counts['raw_accepted']+=match and policy=='raw-exact'
        counts['decoded_accepted']+=match and policy=='decoded-local-exact'
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
