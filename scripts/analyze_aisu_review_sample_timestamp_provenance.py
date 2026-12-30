"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for i,rev in enumerate((2,1,2)):
            (p/"observed").write_bytes(enc({"rev":rev}))
            if i==r["observed"]:
                (p/"captured").write_bytes((p/"observed").read_bytes())
                (p/"capture_position").write_bytes(enc({"position":i}))
        data=(p/"captured").read_bytes()
        receipt={"digest":sha(data),"tick":r["tick"],"observer":r["source"],"epoch":r["epoch"]}
        (p/"receipt").write_bytes(enc(receipt))
        receipt=json.loads((p/"receipt").read_bytes())
        actual=json.loads((p/"capture_position").read_bytes())["position"]
    local=receipt["digest"]==sha(data)
    tick=receipt["tick"]==1
    origin=(receipt["observer"],receipt["epoch"])==("toy-observer-A",2)
    captured=actual==1
    return {"local_digest":local,"tick_match":tick,"source_epoch_match":origin,"capture_match":captured,"review_match":local and tick and origin and captured,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_sample_timestamp_provenance_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
