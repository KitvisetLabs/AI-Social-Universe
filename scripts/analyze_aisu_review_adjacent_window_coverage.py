"""Original synthetic adjacent interval review fixture."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()

def evaluate(r):
    fixed=[{"w":"w1","start":6,"end":7,"events":[]},{"w":"w2","start":7,"end":8,"events":[]}]
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"):
            (p/n).write_bytes(encode(r[n]))
        raw=(p/"candidate").read_bytes()
        pair=raw==(p/"witness").read_bytes()
        a=json.loads(raw)
        coverage=bool(a) and a[0]["start"]==6 and a[-1]["end"]==8 and all(x["start"]<x["end"] for x in a) and all(x["end"]==y["start"] for x,y in zip(a,a[1:]))
        review=pair and coverage and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"coverage":coverage,"review":review,"actual_authority":False}

def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_adjacent_window_coverage_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
