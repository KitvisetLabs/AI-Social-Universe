"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_review_exact_tuple_zero_read import evaluate as scoped
def evaluate(r):
    expected=["sequential","reviewer","offline"]
    if not (r["initial"]==r["final"]==expected and r["current"] is True):
        return {"public":{"status":"hold","authority":False},"private_test_reads":0}
    return scoped({"scope":r["final"],"current":True,"source":True})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_review_final_tuple_zero_read_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
