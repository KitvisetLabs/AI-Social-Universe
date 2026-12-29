"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_review_marker_bytes_scope import evaluate as prior
def evaluate(r):
    a,b=r["caller"],r["terminal"]
    if type(a) is not int or type(b) is not int or not (a==b and 10<=b<18) or r["current"] is not True:
        return {"public":{"status":"hold","authority":False},"private_test_reads":0}
    return prior({"first":"w2","last":"w2","scope":["sequential","reviewer","offline"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_marker_independent_tick_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
