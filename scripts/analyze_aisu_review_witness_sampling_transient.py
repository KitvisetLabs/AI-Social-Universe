"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps({"revision":x,"context":"toy"},sort_keys=True).encode()
def digest(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)/"observed"
        trace=[]
        samples=[]
        for i,rev in enumerate(r["sequence"]):
            p.write_bytes(enc(rev))
            trace.append(digest(p.read_bytes()))
            if i in r["samples"]:
                samples.append(digest(p.read_bytes()))
    return {"endpoint_match":trace[0]==trace[-1],"sample_match":all(v==trace[0] for v in samples),"actual_changes":sum(a!=b for a,b in zip(trace,trace[1:])),"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_witness_sampling_transient_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
