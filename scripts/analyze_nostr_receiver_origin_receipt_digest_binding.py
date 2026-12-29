"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from analyze_nostr_receiver_role_common_writer_boundary import evaluate as prior
def receipt(origin,writer):
    return json.dumps({"origin":origin,"writer":writer,"tick":14},sort_keys=True).encode("utf-8")
EXPECTED=[sha256(receipt("producer","writer1")).digest(),sha256(receipt("independent","writer2")).digest()]
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    with TemporaryDirectory() as d:
        digests=[]
        for i,(origin,writer) in enumerate(((r["producer"],r["pwriter"]),(r["observer"],r["owriter"]))):
            p=Path(d)/str(i)
            p.write_bytes(receipt(origin,writer))
            digests.append(sha256(p.read_bytes()).digest())
    if digests!=EXPECTED:
        return hold
    return prior({"producer_writer":r["pwriter"],"observer_writer":r["owriter"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_origin_receipt_digest_binding_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
