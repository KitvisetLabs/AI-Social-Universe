"""Offline NIP-01 subset on fake records. No relay, signature or publication."""
import json,re
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
HEX=re.compile(r'^[0-9a-f]{64}$')
def matches(event,f):
    for k,v in f.items():
        if k in ('since','until'):
            if type(v) is not int: raise ValueError('time')
            if k=='since' and event['created_at']<v:return False
            if k=='until' and event['created_at']>v:return False
        else:
            if k not in ('ids','authors','kinds') and not re.fullmatch(r'#[A-Za-z]',k):raise ValueError('unsupported filter')
            if not isinstance(v,list):raise ValueError('list expected')
            if k in ('ids','authors','#e','#p') and any(not isinstance(x,str) or not HEX.fullmatch(x) for x in v):raise ValueError('invalid hex')
            if k=='kinds' and any(type(x) is not int or not 0<=x<=65535 for x in v):raise ValueError('kind')
            if k in ('ids','authors','kinds'):
                val=event[{'ids':'id','authors':'pubkey','kinds':'kind'}[k]]
                if val not in v:return False
            elif not any(len(t)>1 and t[0]==k[1:] and t[1] in v for t in event['tags']):return False
    return True
def evaluate(fx):
    result={}
    for c in fx['cases']:
        try:
            # validate each supported key independently before filtering (avoid short-circuit hiding invalid keys)
            for f in c['filters']:
                for k,v in f.items():matches(fx['events'][0],{k:v})
            actual=[e['id'] for e in fx['events'] if any(matches(e,f) for f in c['filters'])]
        except ValueError:actual=None
        if actual!=c['expected_ids']:raise ValueError('fixture mismatch '+c['id'])
        result[c['id']]=None if actual is None else len(actual)
    return {'cases':result,'signature_verifications':0,'relays':0,'published':0}
if __name__=='__main__':
    print(json.dumps(evaluate(json.loads((BASE/'nostr_filter_subset.json').read_text())),indent=2))
