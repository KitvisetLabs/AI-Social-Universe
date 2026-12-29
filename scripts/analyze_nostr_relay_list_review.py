"""Offline NIP-65 metadata distinction, pinned 8b67ed1 (public domain).
https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/65.md
No URL resolution, connection, actual keys, private message or event generation.
"""
import json
from pathlib import Path
from urllib.parse import urlsplit
FILE=Path(__file__).resolve().parents[1]/'research/architecture/nostr_relay_list_review.json'
def split_roles(tags):
    read,write=set(),set()
    for tag in tags:
        if not isinstance(tag,list) or len(tag) not in (2,3) or tag[0]!='r':
            raise ValueError('outside fixture')
        url=tag[1]
        parsed=urlsplit(url)
        if parsed.scheme!='wss' or not parsed.hostname or not parsed.hostname.endswith('.invalid') or parsed.username or parsed.password or parsed.port or parsed.path or parsed.query or parsed.fragment:
            raise ValueError('outside artificial URL subset')
        mark=tag[2] if len(tag)==3 else 'both'
        if mark not in ('read','write','both') or (len(tag)==3 and mark=='both'):
            raise ValueError('unrecognized marker')
        if mark in ('read','both'): read.add(url)
        if mark in ('write','both'): write.add(url)
    return read,write
def load():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_network','actual_event','actual_relay_delivery'))
    return d
def evaluate(d):
    ar,aw=split_roles(d['lists']['author'])
    mr,mw=split_roles(d['lists']['mention'])
    return {'author_write':sorted(aw),'author_read':sorted(ar),'union_public_metadata':sorted(aw|mr)}
if __name__=='__main__':
    d=load()
    result=evaluate(d)
    print(result)
    assert result==d['expected']
