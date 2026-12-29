"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_checkpoint_corollback_boundary import cases as checkpoint_cases,evaluate as checkpoint_review
from analyze_nostr_neutral_review_status import cases as status_cases,evaluate as local_status_review
def evaluate(r):
    c=checkpoint_review(next(x for x in checkpoint_cases() if x["id"]==r["checkpoint"]))
    p=local_status_review(next(x for x in status_cases() if x["id"]==r["status"]))
    state="review_only" if c=="review_only" and p["status"]=="review_only" and r["permit"] is True else "hold"
    return {"state":state,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_independent_permit_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
