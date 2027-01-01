"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
REFS={1:b'{"version":1,"source":"toy-clock","context":"A","tick":21}',2:b'{"version":2,"source":"toy-clock","context":"A","tick":21}'}
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        (p/"clock").write_bytes(REFS[r["candidate"]])
        (p/"expectation").write_bytes(REFS[r["expectation"]])
        (p/"version_floor").write_text(str(r["floor"]),encoding="utf-8")
        def rd(k):
            with (p/k).open("rb") as f:return f.read(257)
        c,e,f=map(rd,("clock","expectation","version_floor"))
        age=json.loads(c)["tick"]-20
        pair=sha(c)==sha(e)
        version=json.loads(c)["version"]==int(f)==r["independent_floor"]
        exact=sha(e)==sha(REFS[r["independent_expected"]])
        return {"toy_age":age,"pair":pair,"version":version,"expectation_pin":exact,"fixture_match":pair and version and exact,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_clock_pin_revision_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
