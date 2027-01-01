"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["page_scope"]!=r["expected_scope"]:
        return "hold_scope"
    if r["finish"] is True:
        return "relay_scope_finish_only"
    seen=set(r["seen"])
    return "new_markers_only" if any(event not in seen for event,_ in r["page"]) else "hold_no_progress"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_page_progress_scope_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
