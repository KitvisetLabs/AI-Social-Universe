"""Review a restricted synthetic NIP-10 marked e-tag shape. No signature or publication."""
import json,re
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]/'research/architecture'
HEX=re.compile(r'^[0-9a-f]{64}$')
def check(c):
    root,parent=c['root'],c['parent']
    if c['post_kind']!=1 or not all(isinstance(x,str) and HEX.fullmatch(x) for x in (root,parent)):return 'hold'
    markers=[]
    for tag in c['marked']:
        if not isinstance(tag,list) or len(tag)!=4 or tag[0]!='e' or tag[2]!='' or tag[3] not in ('root','reply'):
            return 'hold'
        markers.append((tag[3],tag[1]))
    expected=[('root',root)] if parent==root else [('root',root),('reply',parent)]
    return 'shape_matches' if markers==expected else 'hold'
def report(d):
    counts={'shape_matches':0,'hold':0}
    for c in d['cases']:
        x=check(c)
        if x!=c['expect']:raise ValueError('fixture mismatch')
        counts[x]+=1
    return {'counts':counts,'authorized':0,'published':0,'verified_signatures':0}
if __name__=='__main__':
    print(json.dumps(report(json.loads((BASE/'nostr_marked_thread_fixture.json').read_text())),indent=2))
