"""Synthetic scoped event identity control only."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def evaluate(r):
    fixed=[{"window":"w1","event":"r1"},{"window":"w2","event":"r1"}]
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"): (p/n).write_bytes(encode(r[n]))
        raw=(p/"candidate").read_bytes()
        pair=raw==(p/"witness").read_bytes()
        rows=json.loads(raw)
        bare=len({e["event"] for e in rows})
        scoped=len({(e["window"],e["event"]) for e in rows})
        review=pair and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"bare":bare,"scoped":scoped,"review":review,"actual_authority":False}
def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_scoped_event_identity_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
