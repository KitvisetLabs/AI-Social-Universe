"""Compose local R39 WXR review and R37 byte controls, both Apache-2.0 originals.
No outbound network, actual media, signing, publication or rights/consent resolution.
"""
import json
from pathlib import Path
from analyze_wp_wxr_portability_review import load as load_wxr,review
from analyze_nostr_file_hash_review import classify as hash_mark
FILE=Path(__file__).resolve().parents[1]/'research/architecture/wp_nostr_asset_evidence_composition.json'
def load(): return json.loads(FILE.read_text())
def classify(d,host,asset,rights,consent):
    _,statuses=review(d)
    if statuses.get(f'{host}:{asset}')!='marked-byte-match':
        return 'hold-source-bytes'
    original=d['companion_fixture_bytes'][host][str(asset)]
    digest=d['expected_sha256'][host][str(asset)]
    # deliberately no transformation; source and candidate bytes exactly identical
    if hash_mark(original,original,digest,digest,len(original.encode()),'text/plain')!='marked-byte-match':
        return 'hold-source-bytes'
    if rights is not True or consent is not True: return 'hold-rights-or-consent'
    return 'marked-local-only'
def evaluate():
    d=load()
    assert all(d[k] is None for k in ('actual_event','actual_export','actual_rights','actual_consent'))
    wxr=load_wxr()
    return [(r[0],classify(wxr,*r[1:-1]),r[-1]) for r in d['cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
