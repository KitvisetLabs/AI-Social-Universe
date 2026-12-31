"""Original offline documentary transition fixture."""
import json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def evaluate(r):
    fixed={"from":"w1-v2","to":"w2-v3","transition":"migrate"}
    with TemporaryDirectory() as d:
        p=Path(d)
        for n in ("candidate","witness"):
            if r[n] is not None:
                (p/n).write_bytes(encode(r[n]))
        pair=False
        review=False
        if (p/"candidate").is_file() and (p/"witness").is_file():
            raw=(p/"candidate").read_bytes()
            pair=raw==(p/"witness").read_bytes()
            review=pair and hashlib.sha256(raw).digest()==hashlib.sha256(encode(fixed)).digest()
    return {"pair":pair,"review":review,"actual_authority":False}
def cases():
    path=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_scope_transition_record_presence_fixture.json"
    return json.loads(path.read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
