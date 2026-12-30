"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib,tempfile
REFS={1:b'{"version":"floor-v1","epoch":2}',2:b'{"version":"floor-v2","epoch":2}'}
def digest(data): return hashlib.sha256(data).hexdigest()
def receipt(v,source="toy-observer"):
    return json.dumps({"revision":v,"source":source,"reference_sha256":digest(REFS[v])}).encode()
def bounded(path):
    with path.open("rb") as f: return f.read(257)
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        (p/"candidate").write_bytes(REFS[r["candidate"]])
        (p/"receipt").write_bytes(receipt(r["receipt"],r["source"]))
        candidate=bounded(p/"candidate")
        raw=bounded(p/"receipt")
        own_match=json.loads(raw)["reference_sha256"]==digest(candidate)
        expected=receipt(r["independent_expected"])
        exact=len(raw)<=256 and raw==expected
        floor_ok=r["receipt"]>=r["independent_minimum"]
        return {"pair_match":own_match,"exact_receipt":exact,"floor_match":floor_ok,"fixture_match":own_match and exact and floor_ok,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_review_floor_update_receipt_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
