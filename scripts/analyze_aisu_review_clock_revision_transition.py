"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib,tempfile
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def clock(source,rev):return enc({"source":source,"revision":rev,"tick":23})
def receipt(a,b):return enc({"prior":sha(a),"next":sha(b)})
def evaluate(r):
    prior=clock(r["source"],r["prior"])
    candidate=clock(r["source"],r["next"])
    pin=receipt(clock("A",1),clock("A",2))
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for k,v in {"prior":prior,"candidate":candidate,"receipt":receipt(prior,candidate)}.items():
            (p/k).write_bytes(v)
        prior,candidate,observed=((p/k).read_bytes() for k in ("prior","candidate","receipt"))
    return {"local":observed==receipt(prior,candidate),"same_tick":json.loads(prior)["tick"]==json.loads(candidate)["tick"],"transition_pin":observed==pin,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_clock_revision_transition_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
