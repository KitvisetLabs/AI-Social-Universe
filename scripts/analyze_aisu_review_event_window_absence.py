"""Synthetic manifest presence control only."""
import json
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()

def evaluate(row):
    fixed={"empty":[],"nonempty":[{"seq":7,"kind":"review"}]}[row["window"]]
    with TemporaryDirectory() as d:
        p=Path(d)
        for name in ("candidate","witness"):
            if row[name] is not None:
                (p/name).write_bytes(encode(row[name]))
        pair=all((p/name).is_file() for name in ("candidate","witness"))
        if pair:
            raw=(p/"candidate").read_bytes()
            pair=raw==(p/"witness").read_bytes()
        review=pair and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"review":review,"actual_authority":False}

def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_event_window_absence_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"], (r["id"],result)
        print(r["id"],result)
