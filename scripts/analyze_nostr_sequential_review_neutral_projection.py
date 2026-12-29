"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_diagnostic_sequential_purpose_scope import evaluate as sequential
def evaluate(r):
    allowed=r["recipient"] is True and r["permit"] is True and r["source"] is True
    out=sequential({"states":[[3,2],[2,2],[2,3]],"purpose":r["purpose"],"witness":"w2","source":allowed})
    return {"public":{"status":"hold","authority":False},"review_category":"sequential_only" if out["status"]=="review_only" else None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_sequential_review_neutral_projection_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
