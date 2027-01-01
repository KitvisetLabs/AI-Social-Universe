"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
OLD=b'{"revision":1,"origins":{"A":"one","B":"two"}}'
NEW=b'{"revision":2,"origins":{"A":"one","B":"three"}}'
def sha(b):return hashlib.sha256(b).hexdigest()
def receipt(scope,purpose,decision):
    return json.dumps({"prior":sha(OLD),"candidate":sha(NEW),"scope":scope,"purpose":purpose,"decision":decision}).encode()
PIN=receipt(["B"],"neutral-research","review")
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        issued=receipt(r["scope"],r["purpose"],r["decision"])
        for name,data in {"prior":OLD,"candidate":NEW,"review":issued}.items():(p/name).write_bytes(data)
        def rd(k):
            with (p/k).open("rb") as f:return f.read(257)
        a,c,v=map(rd,("prior","candidate","review"))
        d=json.loads(v)
        pair=d["prior"]==sha(a) and d["candidate"]==sha(c)
        scope=d["scope"]==["B"] and d["purpose"]=="neutral-research"
        reference=sha(v)==sha(PIN)
        return {"pair":pair,"scope":scope,"reference":reference,"fixture_match":pair and scope and reference,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_origin_transition_review_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
