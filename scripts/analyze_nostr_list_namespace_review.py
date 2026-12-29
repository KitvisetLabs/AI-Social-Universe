"""NIP-51 list namespace and visibility intent simulation; no real data.
NIPs contributors, public domain per pinned README; 8b67ed1
https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/51.md
"""
import json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'research/architecture/nostr_list_namespace_review.json'
def list_key(owner,kind,d,title):
    if owner not in ('owner-a','owner-b'): return None
    if kind==10003 and d is None: return [owner,kind]
    if kind==30000 and isinstance(d,str) and d: return [owner,kind,d]
    return None
def intent_mark(intent,storage):
    if intent=='public' and storage=='public-tags': return 'marked-only'
    if intent=='private' and storage=='opaque-content-marker': return 'held-private'
    return 'hold'
def evaluate():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_keys','actual_ciphertext','actual_export'))
    return [(r[0],list_key(*r[1:-1]),r[-1]) for r in d['list_cases']]+[(r[0],intent_mark(*r[1:-1]),r[-1]) for r in d['intent_cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
