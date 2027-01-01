"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
def evaluate(r):
    allowed=r["purpose"]=="sequential" and r["witness"]=="w2" and r["source"] is True
    count=0
    if allowed:
        with TemporaryDirectory() as d:
            p=Path(d)/"p";q=Path(d)/"q"
            for i,(u,v) in enumerate(r["states"]):
                p.write_text(str(u));q.write_text(str(v))
                if i==0:p.read_text();count+=1
            q.read_text();count+=1
    return {"read_count":count,"observation":"sequential_only","joint_verified":False,"authority":False,"status":"review_only" if allowed else "hold"}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_sequential_purpose_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
