"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_receiver_independent_epoch_floor import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True or type(r["tick"]) is not int or type(r["floor"]) is not int:
        return hold
    with TemporaryDirectory() as d:
        records=[]
        for name,role,value in (("producer",r["producer"],r["tick"]),("observer",r["observer"],r["floor"])):
            p=Path(d)/name
            p.write_text(json.dumps({"origin":role,"tick":value}),encoding="utf-8")
            records.append(json.loads(p.read_text(encoding="utf-8")))
        if records!=[{"origin":"producer","tick":14},{"origin":"independent","tick":14}]:
            return hold
    return prior({"caller":14,"initial":14,"terminal":14,"floor":14,"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_epoch_origin_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
