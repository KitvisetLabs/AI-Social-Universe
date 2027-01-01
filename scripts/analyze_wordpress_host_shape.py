"""Analyze only artificial WordPress-like record shapes; never export content or authorize."""
from pathlib import Path
import json
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
def analyze(fixture):
    counts={'public_shape_only':0,'hold':0,'invalid':0}
    keys=set()
    for c in fixture['cases']:
        host,p=c.get('host'),c.get('post')
        if host not in {'fixture-a','fixture-b'} or not isinstance(p,dict) or type(p.get('id')) is not int or p['id']<=0:
            outcome='invalid'
        elif p.get('status')!='publish' or not isinstance(p.get('content'),dict) or p['content'].get('protected') is not False:
            outcome='hold'
        else:
            outcome='public_shape_only'
            keys.add((host,p['id']))
        if outcome!=c['expected']:
            raise ValueError('unexpected synthetic classification')
        counts[outcome]+=1
    counts['unique_public_shape_keys']=len(keys)
    if counts!=fixture['expected']:
        raise ValueError('unexpected fixture totals')
    return {'counts':counts,'exported_events':0,'verified_signatures':0,'live_hosts':0}
if __name__=='__main__':
    print(json.dumps(analyze(json.loads((BASE/'wordpress_host_shape_fixture.json').read_text())),indent=2))
