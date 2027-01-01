"""NIP-94 draft/optional offline byte evidence, pinned 8b67ed1, public domain.
https://github.com/nostr-protocol/nips/blob/8b67ed190132be48668d8d0e04384e25f842435c/94.md
Original fixture, not media processing, signed event, ownership or licensing validation.
"""
import json
import hashlib
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'research/architecture/nostr_file_hash_review.json'
def classify(original,served,ox,x,size,mime):
    if not isinstance(original,str) or not isinstance(served,str) or mime!='text/plain':
        return 'hold'
    ob,sb=original.encode('utf-8'),served.encode('utf-8')
    if hashlib.sha256(ob).hexdigest()!=ox or hashlib.sha256(sb).hexdigest()!=x:
        return 'hold'
    if size is not None and (type(size) is not int or size!=len(sb)):
        return 'hold'
    return 'marked-byte-match'
def evaluate():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_file_url','actual_upload','actual_signer','actual_license'))
    return [(r[0],classify(*r[1:-1]),r[-1]) for r in d['cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
