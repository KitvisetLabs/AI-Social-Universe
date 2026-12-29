"""Compose R40/R41 original local evidence, not a production validator.
No real identity, signatures, actual event generation, export, or network.
"""
import json
from pathlib import Path
from analyze_wp_nostr_asset_evidence_composition import classify as asset_mark,load_wxr
from analyze_nostr_asset_comment_scope_review import evaluate as thread_results
FILE=Path(__file__).resolve().parents[1]/'research/architecture/wp_asset_discussion_composition.json'
def classify(wxr,threads,host,asset,rights,consent,thread_case):
    if asset_mark(wxr,host,asset,rights,consent)!='marked-local-only':
        return 'hold-asset'
    if threads.get(thread_case)!='marked-only': return 'hold-thread'
    return 'marked-local-only'
def evaluate():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_event','actual_export','actual_rights','actual_user'))
    wxr=load_wxr()
    threads={name:mark for name,mark,_ in thread_results()}
    return [(r[0],classify(wxr,threads,*r[1:-1]),r[-1]) for r in d['cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
