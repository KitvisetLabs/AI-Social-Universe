"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib
from tempfile import TemporaryDirectory
def encode(v):
    return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def evaluate(row):
    subject={k:row[k] for k in ("revision","source","receipt_id")}
    pinned={"prior":{"revision":2,"source":"A","receipt_id":"r2"},"current":{"revision":3,"source":"B","receipt_id":"r3"}}
    with TemporaryDirectory() as d:
        p=Path(d)
        (p/"capture").write_bytes(encode(subject))
        (p/"receipt").write_bytes(encode({"scope":subject,"digest":hashlib.sha256(encode(subject)).hexdigest()}))
        (p/"pin").write_bytes(encode(pinned))
        raw=(p/"capture").read_bytes()
        got=json.loads(raw)
        receipt=json.loads((p/"receipt").read_bytes())
        pin=json.loads((p/"pin").read_bytes())
        local=got==receipt["scope"] and hashlib.sha256(raw).hexdigest()==receipt["digest"]
        current=local and got==pin["current"] and got["revision"]>pin["prior"]["revision"] and got["receipt_id"]!=pin["prior"]["receipt_id"]
    return {"local_match":local,"review_match":current,"actual_authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_membership_receipt_lifecycle_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
