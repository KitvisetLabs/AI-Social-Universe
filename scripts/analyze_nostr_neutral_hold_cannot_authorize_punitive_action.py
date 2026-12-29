"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_terminal_same_bytes_inode_replacement import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if not all(r[k] is True for k in ("current","noncoercive","review_purpose")):
        return hold
    result=prior({"replace":False,"current":True})
    assert result["public"]==hold["public"]
    return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_hold_cannot_authorize_punitive_action_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
