"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def record(tick,context,decision):
    return json.dumps({"scope":["B"],"purpose":"neutral-research","tick":tick,"context":context,"decision":decision}).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        (p/"receipt").write_bytes(record(r["tick"],r["context"],r["decision"]))
        (p/"clock").write_text(str(r["clock"]),encoding="utf-8")
        def read(k):
            with (p/k).open("rb") as f:return f.read(257)
        raw=read("receipt");d=json.loads(raw)
        tick=int(read("clock"))
        pin=sha(raw)==sha(record(r["expected_tick"],"case-A","review"))
        clock=tick==r["independent_clock"]
        age=tick-d["tick"]
        valid=clock and 0<=age<=2
        return {"receipt_pin":pin,"clock_match":clock,"age":age,"fixture_match":pin and valid,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_origin_transition_validity_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
