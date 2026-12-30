"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
REFS={1:b'{"source":"toy-producer-A","context":"A","revision":1,"tick":21}',2:b'{"source":"toy-producer-B","context":"A","revision":2,"tick":21}'}
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        a,c=REFS[r["prior"]],REFS[r["candidate"]]
        rec=json.dumps({"previous":sha(a),"next":sha(c),"context":r["context"]}).encode()
        pin=json.dumps({"previous":sha(REFS[1]),"next":sha(REFS[2]),"context":"A"}).encode()
        for k,v in {"prior":a,"candidate":c,"receipt":rec}.items():(p/k).write_bytes(v)
        def rd(k):
            with (p/k).open("rb") as f:return f.read(257)
        a,c,u=map(rd,("prior","candidate","receipt"))
        d=json.loads(u)
        local=d["previous"]==sha(a) and d["next"]==sha(c)
        exact=sha(u)==sha(pin)
        return {"local_pair":local,"independent_transition":exact,"same_tick":json.loads(a)["tick"]==json.loads(c)["tick"],"fixture_match":local and exact,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_observation_producer_transition_receipt_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
