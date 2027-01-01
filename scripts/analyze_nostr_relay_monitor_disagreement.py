"""Original offline evidence fixture; no live operation."""
import json
from pathlib import Path
def evaluate(r):
    obs=[o for o in r["observations"] if o["same_scope"] is True and o["fresh"] is True]
    if not obs:
        return "unverified_no_block"
    if any(o["value"] is not r["claim"] for o in obs):
        return "hold_disagreement"
    if len({o["source"] for o in obs})<2:
        return "single_unverified"
    return "review_candidate"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_relay_monitor_disagreement_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
