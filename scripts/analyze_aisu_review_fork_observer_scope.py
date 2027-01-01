"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib,tempfile
def encode(source,tag):
    return json.dumps({"source":source,"revision":2,"payload":tag}).encode()
def evaluate(r):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        for i,pair in enumerate(r["rows"]):
            if pair is not None: (p/str(i)).write_bytes(encode(*pair))
        records=[]
        for i in range(2):
            try:
                with (p/str(i)).open("rb") as f: data=f.read(257)
                if len(data)<=256: records.append(json.loads(data))
            except (OSError,ValueError): pass
        unique={x["source"] for x in records}
        payloads={hashlib.sha256(x["payload"].encode()).hexdigest() for x in records}
        naive=len(records)==2 and len(payloads)==1
        scope=len(records)==2 and unique=={"toy-A","toy-B"}
        status="hold-observer-scope" if not scope else ("review-consistent" if len(payloads)==1 else "hold-conflict")
        return {"naive":naive,"observer_scope":scope,"status":status,"authority":False,"punitive":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_observer_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
