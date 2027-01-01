"""Original offline documentary succession fixture."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def evaluate(r):
    fixed=[{"opaque":"id7","v":2,"scope":"w1"},{"opaque":"id7","v":3,"scope":"w2"}]
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"): (p/n).write_bytes(encode(r[n]))
        raw=(p/"candidate").read_bytes()
        pair=raw==(p/"witness").read_bytes()
        a,b=json.loads(raw)
        successor=b["v"]==a["v"]+1 and a["opaque"]==b["opaque"]
        review=pair and successor and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"successor":successor,"review":review,"actual_authority":False}
def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_scope_version_succession_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
