"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib,tempfile
def data(tag):
    return json.dumps({"revision":2,"tag":tag,"epoch":2}).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        for name,tag in zip(("first","second"),r["observations"]):
            if tag is not None: (p/name).write_bytes(data(tag))
        hashes=[]
        for name in ("first","second"):
            try:
                with (p/name).open("rb") as f: hashes.append(sha(f.read(257)))
            except FileNotFoundError: pass
        distinct=len(set(hashes))
        state="hold-incomplete" if len(hashes)!=2 else ("hold-conflict" if distinct!=1 else "review-consistent")
        return {"observed":len(hashes),"distinct":distinct,"status":state,"authority":False,"punitive":False,"details_exported":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_neutral_hold_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
