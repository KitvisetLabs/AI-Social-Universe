"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_review_witness_independence_boundary import evaluate as witness
def evaluate(r):
    gate=witness({"local":"b","permit_state":"b","witness":"b","origin":r["origin"],"independent":r["independent"],"final":r["final"]})
    return {"status":"review_only" if gate["state"]=="review_only" and r["ws"]=="b" else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_public_neutral_witness_projection_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
