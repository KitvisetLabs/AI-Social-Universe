"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_manifest_freshness_replay import cases as review_cases,evaluate as evaluate_review
def evaluate(r):
    row=next((x for x in review_cases() if x["id"]==r["case"]),None)
    if row is None:
        return {"status":"unavailable","authority":False}
    state=evaluate_review(row)
    return {"status":"review_only" if state=="review_only" else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_review_status_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
