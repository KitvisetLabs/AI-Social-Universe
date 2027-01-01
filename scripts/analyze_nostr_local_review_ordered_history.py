"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_local_review_challenge_replay import evaluate as single_review
def evaluate(r):
    same=r["anchor"] is not None and r["local"]==r["anchor"]
    latest=bool(r["local"]) and r["local"][-1]==r["marker"]
    single=single_review({"anchor":same,"permit":r["permit"],"saved":r["marker"],"expected":r["marker"],"seen":r["local"]})
    return {"state":"review_only" if latest and single["state"]=="review_only" else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_local_review_ordered_history_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
