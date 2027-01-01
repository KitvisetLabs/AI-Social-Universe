"""Original synthetic window scope fixture."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()

def evaluate(r):
    fixed={"window":"w2","start":7,"end":8,"events":[]}
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"):
            if r[n] is not None:
                (p/n).write_bytes(encode(r[n]))
        pair=False
        review=False
        if (p/"candidate").is_file() and (p/"witness").is_file():
            candidate=(p/"candidate").read_bytes()
            witness=(p/"witness").read_bytes()
            pair=candidate==witness
            review=pair and hashlib.sha256(candidate).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"review":review,"actual_authority":False}

def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_event_window_scope_pin_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"], (r["id"],result)
        print(r["id"],result)
