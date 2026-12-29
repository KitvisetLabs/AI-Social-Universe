"""Illustrative local NIP-01 storage selection subset. No actual relay or verified events."""
import json
import re
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
HEX=re.compile(r'^[0-9a-f]{64}$')
def choose(events):
    by_key={}
    skips={'ephemeral_skipped':0,'unsupported_addressable_skipped':0}
    for e in events:
        if not HEX.fullmatch(e['id']) or not HEX.fullmatch(e['pubkey']) or type(e['kind']) is not int or type(e['created_at']) is not int:
            raise ValueError('invalid synthetic shape')
        k=e['kind']
        if 20000<=k<30000:
            skips['ephemeral_skipped']+=1
            continue
        if 30000<=k<40000:
            if not isinstance(e.get('d'),str):
                # intentionally limited fixture: no decision for missing/ambiguous d tags
                skips['unsupported_addressable_skipped']+=1
                continue
            key=('addressable',e['pubkey'],k,e['d'])
        elif k in (0,3) or 10000<=k<20000:key=('replaceable',e['pubkey'],k)
        elif k in (1,2) or 4<=k<45 or 1000<=k<10000:key=('regular',e['id'])
        else:raise ValueError('unsupported kind')
        old=by_key.get(key)
        if old is None or (-e['created_at'],e['id'])<(-old['created_at'],old['id']):
            by_key[key]=e
    return {'retained_ids':sorted(e['id'] for e in by_key.values()),**skips}
def analyze(d):
    result=choose(d['events'])
    if result!=d['expected'] or choose(list(reversed(d['events'])))!=result:
        raise ValueError('fixture mismatch or order sensitivity')
    return {'result':result,'observations':len(d['events']),'authenticated_events':0,'relays':0}
if __name__=='__main__':
    print(json.dumps(analyze(json.loads((BASE/'nostr_event_selection_fixture.json').read_text())),indent=2))
