"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_review_revocation_order_boundary import evaluate as revocation_review
def evaluate(r):
    base=revocation_review({"permitversion":"b","permit":r["permit"],"scope":True,"anchor":"b","revoked":r["local_rev"]})
    ok=base["state"]=="review_only" and r["external_rev"] is not None and r["local_rev"]==r["external_rev"] and r["final"] is True
    return {"state":"review_only" if ok else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_review_revocation_persistence_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
