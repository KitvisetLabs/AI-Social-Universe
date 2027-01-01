"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def clock(rev):return enc({"source":"toy-A","rev":rev,"tick":23})
def receipt(a,b):return enc({"prior":sha(a),"next":sha(b)})
def evaluate(r):
    old,new=clock(r["prior"]),clock(r["next"])
    independent=receipt(clock(1),clock(2))
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for k,v in {"old":old,"new":new,"receipt":receipt(old,new),"caller_history":receipt(clock(r["hprior"]),clock(r["hnext"]))}.items():
            (p/k).write_bytes(v)
        old,new,rec,hist=((p/k).read_bytes() for k in ("old","new","receipt","caller_history"))
    return {"local":rec==receipt(old,new),"caller_history_match":rec==hist,"retained_history_match":rec==independent,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_clock_retained_history_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
