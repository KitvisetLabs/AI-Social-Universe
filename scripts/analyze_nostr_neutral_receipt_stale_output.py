"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_neutral_receipt_unexpected_failure import publish
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"receipt"
        if r["old"]:
            publish(p,None)
        current=False
        try:
            publish(p,r["error"])
            current=True
        except OSError:
            pass
        if p.exists():
            assert p.read_bytes()==b'{"authority":false,"status":"hold"}'
        return {"exists":p.exists(),"current":current,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_stale_output_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
