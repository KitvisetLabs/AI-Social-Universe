"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
PIN=b'{"context":"A","endpoint":"toy-A","revision":2,"observed_tick":21}'
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        rec=json.dumps({"context":"A","endpoint":"toy-A","revision":2,"observed_tick":r["receipt_tick"]},separators=(",",":")).encode()
        obs=json.dumps({"context":"A","endpoint":"toy-A","revision":2,"observed_tick":r["observed_tick"]},separators=(",",":")).encode()
        for k,v in {"receipt":rec,"observation":obs,"clock":str(r["review_tick"]).encode()}.items():(p/k).write_bytes(v)
        def rd(k):
            with (p/k).open("rb") as f:return f.read(257)
        a,c,w=map(rd,("receipt","observation","clock"))
        d=json.loads(c)
        pair=a==c
        pin=sha(a)==sha(PIN)
        age=int(w)-d["observed_tick"]
        window=0<=age<=2 and int(w)==r["independent_review_tick"]
        return {"pair":pair,"independent_pin":pin,"age":age,"window":window,"fixture_match":pair and pin and window,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_observation_time_receipt_pin_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
