"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_neutral_public_receipt_minimal_bytes import evaluate as prior
def evaluate(r):
    fixed={"status":"hold","authority":False}
    try:
        if r["fail"] is True:
            raise ValueError("synthetic-private-reason")
        prior({"current":True,"noncoercive":True,"review_purpose":True})
    except ValueError:
        pass
    with TemporaryDirectory() as d:
        p=Path(d)/"public"
        p.write_bytes(json.dumps(fixed,sort_keys=True,separators=(",",":")).encode("utf-8"))
        assert p.read_bytes()==b'{"authority":false,"status":"hold"}'
        return json.loads(p.read_bytes())
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_failure_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
