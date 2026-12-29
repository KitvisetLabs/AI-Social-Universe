"""NIP-22 comment scope, narrow local file event/regular comment subset.
https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/22.md
Public-domain upstream; original synthetic shape check, no actual keys/signatures or event I/O.
"""
import json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'research/architecture/nostr_asset_comment_scope_review.json'
def classify(nodes,kind,tags):
    if kind!=1111 or len(tags)!=6: return 'hold'
    if any(not isinstance(t,list) or len(t)!=2 for t in tags): return 'hold'
    m=dict(tags)
    if set(m)!=set(('E','K','P','e','k','p')): return 'hold'
    root,parent=nodes.get(m['E']),nodes.get(m['e'])
    if root is None or parent is None: return 'hold'
    if root['kind']!='1063' or root['root']!=m['E'] or parent['root']!=m['E']:
        return 'hold'
    if parent['kind'] not in ('1063','1111'): return 'hold'
    if (m['K'],m['P'],m['k'],m['p'])!=(root['kind'],root['author'],parent['kind'],parent['author']):
        return 'hold'
    return 'marked-only'
def evaluate():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_event','actual_key','actual_publication'))
    return [(r[0],classify(d['nodes'],*r[1:-1]),r[-1]) for r in d['cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
