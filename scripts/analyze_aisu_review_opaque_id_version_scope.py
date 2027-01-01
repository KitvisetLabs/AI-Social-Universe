"""Original synthetic opaque ID scope control."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def evaluate(r):
    fixed=[{"opaque":"id7","v":2,"scope":"w1"},{"opaque":"id8","v":2,"scope":"w2"}]
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"): (p/n).write_bytes(encode(r[n]))
        raw=(p/"candidate").read_bytes()
        pair=raw==(p/"witness").read_bytes()
        rows=json.loads(raw)
        unique=len({v["opaque"] for v in rows})==len(rows)
        review=pair and unique and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"unique":unique,"review":review,"actual_authority":False}
def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_opaque_id_version_scope_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
