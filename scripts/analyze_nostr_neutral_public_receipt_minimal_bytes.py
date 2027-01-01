"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_neutral_hold_cannot_authorize_punitive_action import evaluate as prior
def evaluate(r):
    prior(r)
    fixed={"status":"hold","authority":False}
    with TemporaryDirectory() as d:
        p=Path(d)/"public"
        p.write_bytes(json.dumps(fixed,sort_keys=True,separators=(",",":")).encode("utf-8"))
        payload=p.read_bytes()
    assert payload==b'{"authority":false,"status":"hold"}'
    return json.loads(payload)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_public_receipt_minimal_bytes_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
