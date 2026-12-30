"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def record(a,b):return enc({"prior":a,"next":b,"context":"toy-review"})
def digest(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    observed=record(r["prior"],r["next"])
    retained=record(*r["retained"])
    fixed=record(1,2)
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for k,v in {"observed":observed,"retained":retained,"origin":enc({"writer":r["writer"]}),"fixed":fixed}.items():
            (p/k).write_bytes(v)
        observed,retained,origin,fixed=((p/k).read_bytes() for k in ("observed","retained","origin","fixed"))
    same=digest(observed)==digest(retained)
    separate=json.loads(origin)["writer"]=="independent"
    history=observed==fixed
    return {"byte_match":same,"separate_origin":separate,"fixed_history":history,"neutral_review":same and separate and history,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_history_common_writer_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
