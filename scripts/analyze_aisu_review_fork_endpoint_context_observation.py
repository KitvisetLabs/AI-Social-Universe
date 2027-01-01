"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
PIN=b'{"endpoint":"toy-A","context":"case-A","revision":2,"purpose":"neutral-review"}'
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        rec=json.dumps({"endpoint":r["endpoint"],"context":r["context"],"revision":r["revision"],"purpose":r["purpose"]},separators=(",",":")).encode()
        (p/"receipt").write_bytes(rec)
        (p/"expected").write_bytes(PIN)
        (p/"observation").write_bytes(json.dumps({"endpoint":r["observed_endpoint"],"context":r["observed_context"],"revision":r["observed_revision"]}).encode())
        def rd(name):
            with (p/name).open("rb") as f:return f.read(257)
        a,b,c=map(rd,("receipt","expected","observation"))
        x,y=json.loads(a),json.loads(c)
        local=all(x[k]==y[k] for k in ("endpoint","context","revision"))
        exact=sha(a)==sha(b)
        return {"locally_consistent":local,"independent_pin":exact,"fixture_match":local and exact,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_endpoint_context_observation_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
