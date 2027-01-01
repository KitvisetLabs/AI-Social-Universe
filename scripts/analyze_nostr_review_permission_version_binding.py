"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_local_review_ordered_history import evaluate as ordered
def evaluate(r):
    base=ordered({"local":["a",r["marker"]],"anchor":["a",r["anchor"]],"marker":r["marker"],"permit":r["permit"]})
    ok=base["state"]=="review_only" and r["permitversion"]==r["anchor"] and r["scope"] is True
    return {"state":"review_only" if ok else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_review_permission_version_binding_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
