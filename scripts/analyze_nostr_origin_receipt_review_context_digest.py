"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from analyze_nostr_receiver_origin_receipt_digest_binding import evaluate as prior
def receipt(role,review):
    return json.dumps({"origin":role,"review":review,"tick":14},sort_keys=True).encode("utf-8")
EXPECTED=[sha256(receipt("producer","review-2")).digest(),sha256(receipt("independent","review-2")).digest()]
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    with TemporaryDirectory() as d:
        digests=[]
        for i,(origin,review) in enumerate((("producer",r["producer_review"]),("independent",r["observer_review"]))):
            p=Path(d)/str(i)
            p.write_bytes(receipt(origin,review))
            digests.append(sha256(p.read_bytes()).digest())
    if digests!=EXPECTED:
        return hold
    return prior({"producer":"producer","observer":"independent","pwriter":"writer1","owriter":"writer2","current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_origin_receipt_review_context_digest_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
