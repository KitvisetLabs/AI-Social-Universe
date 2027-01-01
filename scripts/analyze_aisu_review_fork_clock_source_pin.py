"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
PIN=b'{"source":"toy-review-clock","context":"case-A","tick":21}'
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        clock=json.dumps({"source":r["source"],"context":r["context"],"tick":r["tick"]},separators=(",",":")).encode()
        if r["pretty"]: clock=json.dumps(json.loads(clock),indent=2).encode()
        (p/"clock").write_bytes(clock)
        (p/"review").write_bytes(b'{"context":"case-A","tick":20}')
        def rd(k):
            with (p/k).open("rb") as f:return f.read(257)
        c,v=rd("clock"),rd("review")
        x,y=json.loads(c),json.loads(v)
        age=x["tick"]-y["tick"]
        time=0<=age<=2
        exact=sha(c)==sha(PIN)
        return {"toy_age":age,"numeric_window":time,"clock_pin":exact,"fixture_match":time and exact,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_clock_source_pin_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
