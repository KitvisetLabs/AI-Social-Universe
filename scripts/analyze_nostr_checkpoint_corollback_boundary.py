"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["saved"]!=r["expected"]:
        return "hold_local"
    if type(r["external_floor"]) is not int or r["external_scope"] is not True:
        return "hold_independent"
    if r["saved"]!=r["external_floor"]:
        return "hold_stale"
    return "review_only"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_checkpoint_corollback_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
