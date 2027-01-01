"""Synthetic shared boundary control only."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def evaluate(r):
    fixed=[{"lo":6,"hi":7,"events":[]},{"lo":7,"hi":8,"events":[{"tick":7,"id":"event7"}]}]
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"): (p/n).write_bytes(encode(r[n]))
        raw=(p/"candidate").read_bytes()
        pair=raw==(p/"witness").read_bytes()
        candidate=json.loads(raw)
        within=all(w["lo"]<=e["tick"]<w["hi"] for w in candidate for e in w["events"])
        review=pair and within and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"within":within,"review":review,"actual_authority":False}
def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_boundary_event_attribution_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
