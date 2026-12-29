"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
FIXED=b'{"authority":false,"status":"hold"}'
def publish(p,cut):
    with p.open("wb") as f:
        if cut is None:
            f.write(FIXED)
        else:
            f.write(FIXED[:cut])
            raise OSError("synthetic interruption")
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"receipt"
        if r["old"]:
            p.write_bytes(FIXED)
        current=False
        try:
            publish(p,r["cut"])
            current=True
        except OSError:
            pass
        return {"exists":p.exists(),"exact":p.exists() and p.read_bytes()==FIXED,"current":current,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_partial_write_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
