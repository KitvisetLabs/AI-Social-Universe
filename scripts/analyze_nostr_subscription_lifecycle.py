"""Synthetic subscription state model. No network sends or authenticated events."""
from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
def step(state,row,connections):
    c,op,s=row['c'],row['op'],row['sub']
    if c not in connections:raise ValueError('unknown fixture connection')
    if op=='DISCONNECT':
        for key in list(state):
            if key[0]==c:del state[key]
        return 'connection_cleared'
    if not isinstance(s,str) or not 1<=len(s)<=64:return 'invalid_subscription_id'
    k=(c,s)
    if op=='REQ':
        outcome='replaced' if k in state else 'created'
        state[k]=False
        return outcome
    if op not in ('EOSE','EVENT','CLOSE','CLOSED'):raise ValueError('unsupported fixture action')
    if k not in state:return 'unknown_subscription'
    if op=='EOSE':
        state[k]=True
        return 'initial_complete'
    if op=='EVENT':return 'active_subscription_shape'
    del state[k]
    return 'closed'
def run(fixture):
    state={}
    outcomes={}
    for r in fixture['sequence']:
        actual=step(state,r,fixture['fixture_connections'])
        if actual!=r['expect']:raise ValueError('fixture mismatch')
        outcomes[actual]=outcomes.get(actual,0)+1
    return {'steps':len(fixture['sequence']),'outcomes':outcomes,'remaining':len(state),
            'network_connections':0,'authenticated_events':0,'published_events':0}
if __name__=='__main__':
    print(json.dumps(run(json.loads((BASE/'nostr_subscription_lifecycle.json').read_text())),indent=2))
