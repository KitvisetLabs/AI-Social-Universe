"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_clock_fixture_exact_bytes import evaluate as prior
def evaluate(r):
    expected=["sequential","reviewer","offline"]
    if r["initial"]!=expected or r["final"]!=expected or r["current"] is not True:
        return {"public":{"status":"hold","authority":False},"private_test_reads":0}
    return prior({"caller":14,"first":"14","last":"14","current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_scope_before_clock_observations_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
