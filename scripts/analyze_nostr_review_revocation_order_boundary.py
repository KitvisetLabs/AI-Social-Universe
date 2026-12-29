"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_review_permission_version_binding import evaluate as version_review
def evaluate(r):
    base=version_review({"marker":r["anchor"],"anchor":r["anchor"],"permitversion":r["permitversion"],"permit":r["permit"],"scope":r["scope"]})
    rank={"a":1,"b":2,"c":3}
    older=r["revoked"] in rank and r["permitversion"] in rank and rank[r["revoked"]]<rank[r["permitversion"]]
    return {"state":"review_only" if base["state"]=="review_only" and older else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_review_revocation_order_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
