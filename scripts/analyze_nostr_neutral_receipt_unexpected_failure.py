"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
def validate(error):
    if error is not None:
        raise {"ValueError":ValueError,"OSError":OSError,"RuntimeError":RuntimeError}[error]("synthetic-private")
def publish(path,error):
    try:
        validate(error)
    except ValueError:
        pass
    path.write_bytes(b'{"authority":false,"status":"hold"}')
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"receipt"
        try:
            publish(p,r["error"])
        except (OSError,RuntimeError):
            assert not p.exists()
        return {"published":p.exists(),"receipt":json.loads(p.read_bytes()) if p.exists() else None}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_unexpected_failure_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
