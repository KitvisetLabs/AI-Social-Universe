"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
REFS={1:b'{"revision":1,"origins":{"A":"one","B":"two"}}',2:b'{"revision":2,"origins":{"A":"one","B":"three"}}'}
def sha(x): return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        (p/"manifest").write_bytes(REFS[r["candidate"]])
        (p/"review").write_bytes(REFS[r["review"]])
        (p/"revision").write_text(str(r["witness"]),encoding="utf-8")
        def bounded(name):
            with (p/name).open("rb") as f:return f.read(257)
        c,v,w=map(bounded,("manifest","review","revision"))
        candidate_rev=json.loads(c)["revision"]
        pair=c==v
        pin=sha(v)==sha(REFS[r["expected"]])
        current=candidate_rev==int(w)==r["independent_minimum"]
        return {"pair":pair,"review_pin":pin,"current_scope":current,"fixture_match":pair and pin and current,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_origin_manifest_update_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
