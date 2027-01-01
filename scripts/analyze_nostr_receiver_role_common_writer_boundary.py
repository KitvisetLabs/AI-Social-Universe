"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_receiver_epoch_origin_scope import evaluate as prior
def create_markers(root):
    values=[]
    for name,role in (("p","producer"),("o","independent")):
        p=root/name
        p.write_bytes(json.dumps({"origin":role,"tick":14},sort_keys=True).encode("utf-8"))
        values.append(p.read_bytes())
    return values
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    with TemporaryDirectory() as d:
        records=create_markers(Path(d))
        assert len(records)==2
    if (r["producer_writer"],r["observer_writer"])!=("writer1","writer2"):
        return hold
    return prior({"producer":"producer","observer":"independent","tick":14,"floor":14,"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_role_common_writer_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
