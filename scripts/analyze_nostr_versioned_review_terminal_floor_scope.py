"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_versioned_origin_review_receipt import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    observed=[]
    with TemporaryDirectory() as d:
        for i,k in enumerate(("producer","observer","floor")):
            if type(r[k]) is not str:
                return hold
            p=Path(d)/str(i)
            p.write_bytes(r[k].encode("utf-8"))
            observed.append(p.read_bytes())
    if observed!=[b"v2"]*3:
        return hold
    return prior({"pversion":r["producer"],"oversion":r["observer"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_versioned_review_terminal_floor_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
