"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def record(claimed,capture,origin,epoch,data):
    return enc({"claim_tick":claimed,"capture":capture,"origin":origin,"epoch":epoch,"context":"toy","digest":sha(data)})
def evaluate(r):
    timeline=[enc({"rev":2}),enc({"rev":1}),enc({"rev":2})]
    pin=record(1,1,"A",2,timeline[1])
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for i,raw in enumerate(timeline):
            (p/"observation").write_bytes(raw)
            if i==r["capture"]:
                (p/"capture").write_bytes((p/"observation").read_bytes())
                (p/"capture_position").write_bytes(enc(i))
        raw=(p/"capture").read_bytes()
        observed=record(r["claimed"],r["capture"],r["origin"],r["epoch"],raw)
        (p/"receipt").write_bytes(observed)
        observed=(p/"receipt").read_bytes()
        pos=json.loads((p/"capture_position").read_bytes())
    local=json.loads(observed)["digest"]==sha(raw)
    exact=observed==pin
    capture=pos==1
    return {"local_digest":local,"wrapper_pin":exact,"capture_pin":capture,"neutral_review":local and exact and capture,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_capture_receipt_exact_pin_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
