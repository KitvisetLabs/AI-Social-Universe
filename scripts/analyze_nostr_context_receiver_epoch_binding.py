"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_strict_review_context_bytes import evaluate as prior,parse
def evaluate(r):
    if r["current"] is not True or r["first_epoch"]!="r2" or r["last_epoch"]!="r2" or parse(r["initial"]) is None or parse(r["final"]) is None:
        return {"public":{"status":"hold","authority":False},"private_test_reads":0}
    return prior(r)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_context_receiver_epoch_binding_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
