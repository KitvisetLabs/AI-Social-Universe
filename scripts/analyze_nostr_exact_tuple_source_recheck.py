"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_review_final_tuple_zero_read import evaluate as prior
def evaluate(r):
    if r["source_initial"]!="w2" or r["source_final"]!="w2" or r["current"] is not True or r["initial"]!=["sequential","reviewer","offline"] or r["final"]!=r["initial"]:
        return {"public":{"status":"hold","authority":False},"private_test_reads":0}
    return prior(r)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_exact_tuple_source_recheck_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
