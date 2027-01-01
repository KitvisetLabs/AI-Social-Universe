"""Owner plan LM-003 pp78–84, CC BY 4.0 document; no third-party code copied.
https://github.com/KitvisetLabs/Love-Money-AI-GPTs/blob/1c3e206abc5d7836815985366c5b81ebe188899c/datasets/drive-import/records/business/LM-003-ai-infrastructure-startup.jsonl
Local synthetic state evidence, not legal advice or permission engine.
"""
import json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/'research/architecture/lm003_rights_gate_crosswalk.json'
def classify(state,checks,identity_marker):
    if state!='CLEARED' or len(checks)!=5 or any(x is not True for x in checks):
        return 'hold'
    return 'marked-only'
def evaluate():
    d=json.loads(FILE.read_text())
    assert all(d[k] is None for k in ('actual_identity','actual_license','actual_access','actual_marketplace'))
    return [(r[0],classify(*r[1:-1]),r[-1]) for r in d['cases']]
if __name__=='__main__':
    for name,got,expected in evaluate():
        print(name,got)
        assert got==expected
