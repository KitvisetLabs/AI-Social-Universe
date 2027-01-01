"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
OLD=b'{"version":1,"source":"toy-clock","context":"A","tick":21}'
NEW=b'{"version":2,"source":"toy-clock","context":"A","tick":21}'
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    prior=OLD if r["prior"]==1 else NEW
    candidate=NEW if r["candidate"]==2 else OLD
    rec=json.dumps({"prior":sha(prior),"candidate":sha(candidate),"endpoint":r["endpoint"],"purpose":r["purpose"]}).encode()
    pin=json.dumps({"prior":sha(OLD),"candidate":sha(NEW),"endpoint":"toy-endpoint-A","purpose":"neutral-review"}).encode()
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for name,v in {"prior":prior,"candidate":candidate,"receipt":rec}.items():(p/name).write_bytes(v)
        def rd(k):
            with (p/k).open("rb") as f:return f.read(257)
        a,c,u=map(rd,("prior","candidate","receipt"))
        d=json.loads(u)
        pair=d["prior"]==sha(a) and d["candidate"]==sha(c)
        scope=d["endpoint"]=="toy-endpoint-A" and d["purpose"]=="neutral-review"
        exact=sha(u)==sha(pin)
        return {"pair":pair,"endpoint_scope":scope,"receipt_pin":exact,"fixture_match":pair and scope and exact,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_clock_transition_endpoint_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
