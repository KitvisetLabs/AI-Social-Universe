"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile, hashlib
def enc(x): return json.dumps(x, sort_keys=True,separators=(",",":")).encode()
def digest(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    review=enc({"reviewer":"toy-reviewer","start":22,"expiry":24})
    clock=enc({"source":r["source"],"revision":r["rev"],"tick":r["tick"]})
    receipt=enc({"review":digest(review),"clock":digest(clock)})
    expected=enc({"source":"toy-clock-A","revision":2})
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for k,v in {"review":review,"clock":clock,"receipt":receipt,"expected":expected}.items():
            (p/k).write_bytes(v)
        review,clock,receipt,expected=((p/k).read_bytes() for k in ("review","clock","receipt","expected"))
    d,c,u=map(json.loads,(review,clock,receipt))
    local=u=={"review":digest(review),"clock":digest(clock)}
    window=d["start"]<=c["tick"]<=d["expiry"]
    scope=enc({k:c[k] for k in ("source","revision")})==expected
    return {"review_local":local,"tick_in_window":window,"clock_scope":scope,"match":local and window and scope,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_transition_review_clock_provenance_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
