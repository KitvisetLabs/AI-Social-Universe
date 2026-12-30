"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(rev):return json.dumps({"context":"toy","rev":rev,"tick":23},sort_keys=True).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        baseline=enc(2)
        (p/"witness").write_bytes(baseline)
        (p/"first").write_bytes(baseline)
        initial=(p/"witness").read_bytes()
        (p/"observed").write_bytes(enc(r["next"]))
        if r["restore"]:
            (p/"witness").write_bytes(enc(0))
            (p/"witness").write_bytes(enc(r["witness"]))
        candidate=(p/"observed").read_bytes()
        (p/"receipt").write_text(sha(candidate))
        witnessed=(p/"witness").read_bytes()
        local=(p/"receipt").read_text()==sha(candidate)
        fixed=(p/"first").read_bytes()==initial
        same=candidate==witnessed
        unchanged=witnessed==initial
    return {"local":local,"persisted_match":same,"snapshot_unchanged":unchanged,"neutral_review":local and same and unchanged and fixed,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_persisted_witness_lifecycle_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
