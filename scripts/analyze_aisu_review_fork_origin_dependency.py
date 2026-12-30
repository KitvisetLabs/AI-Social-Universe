"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for i,(label,origin,payload) in enumerate(r["observations"]):
            (p/str(i)).write_bytes(json.dumps({"label":label,"origin":origin,"payload":payload}).encode())
        rows=[]
        for i in range(2):
            with (p/str(i)).open("rb") as f: raw=f.read(257)
            if len(raw)<=256: rows.append(json.loads(raw))
        labels={x["label"] for x in rows}=={"A","B"}
        payload_match=len({hashlib.sha256(x["payload"].encode()).hexdigest() for x in rows})==1
        origins={x["origin"] for x in rows}
        distinct=len(origins)==2
        matches=all(x["origin"]==r["expected_origins"].get(x["label"]) for x in rows)
        return {"naive_scope_match":labels and payload_match,"distinct_declared_origins":distinct,"origin_scope":matches,"fixture_match":labels and payload_match and distinct and matches,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_origin_dependency_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
