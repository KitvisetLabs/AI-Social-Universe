"""Original offline namespaced key ambiguity fixture."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def evaluate(r):
    fixed=[{"ns":"a:b","window":"c","id":"r1"},{"ns":"a","window":"b:c","id":"r1"}]
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"): (p/n).write_bytes(encode(r[n]))
        raw=(p/"candidate").read_bytes()
        pair=raw==(p/"witness").read_bytes()
        rows=json.loads(raw)
        tuples=[(v["ns"],v["window"],v["id"]) for v in rows]
        joined=len({":".join(t) for t in tuples})
        distinct=len(set(tuples))
        review=pair and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"joined":joined,"tuple":distinct,"review":review,"actual_authority":False}
def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_namespace_key_collision_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
