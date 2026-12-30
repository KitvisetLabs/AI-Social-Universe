"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
PIN=b'{"source":"toy-producer-A","context":"A","revision":2,"observed_tick":21}'
def sha(x):return hashlib.sha256(x).hexdigest()
def encode(source,revision,tick):
    return json.dumps({"source":source,"context":"A","revision":revision,"observed_tick":tick},separators=(",",":")).encode()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        a=encode(*r["receipt"]);c=encode(*r["observation"])
        for k,v in {"receipt":a,"observation":c,"clock":str(r["review_tick"]).encode()}.items():(p/k).write_bytes(v)
        def rd(k):
            with (p/k).open("rb") as f:return f.read(257)
        a,c,w=map(rd,("receipt","observation","clock"))
        age=int(w)-json.loads(c)["observed_tick"]
        pair=a==c
        reference=sha(a)==sha(PIN)
        time=0<=age<=2 and int(w)==r["independent_clock"]
        return {"pair":pair,"producer_pin":reference,"age":age,"time_scope":time,"fixture_match":pair and reference and time,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_observation_producer_revision_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
