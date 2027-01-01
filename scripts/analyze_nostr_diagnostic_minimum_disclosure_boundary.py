"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_public_neutral_witness_projection import evaluate as public_projection
def evaluate(r):
    public=public_projection({"origin":"store1","independent":True,"final":True,"ws":"b"})
    allowed=r["role"]=="reviewer" and r["scope"]=="b" and r["consent"] is True
    return {"public":public,"review_diagnostic":"category_only" if allowed else None}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_minimum_disclosure_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
