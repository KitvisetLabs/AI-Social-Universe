"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def rec(e,t):return enc({"source":"toy-A","epoch":e,"tick":t,"body":"same"})
def pair(a,b):return enc({"previous":sha(a),"next":sha(b)})
def evaluate(r):
    old,new=rec(r["pe"],r["pt"]),rec(r["ce"],r["ct"])
    fixed=pair(rec(2,9),rec(3,0))
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for k,v in {"old":old,"new":new,"pair":pair(old,new)}.items():
            (p/k).write_bytes(v)
        old,new,obs=((p/k).read_bytes() for k in ("old","new","pair"))
    return {"local_pair":obs==pair(old,new),"same_numeric_tick":json.loads(old)["tick"]==json.loads(new)["tick"],"exact_transition":obs==fixed,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_capture_epoch_rollover_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
