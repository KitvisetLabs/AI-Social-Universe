"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib
from tempfile import TemporaryDirectory
def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":")).encode()
def evaluate(row):
    candidate={k:row[k] for k in ("source","epoch","tick")}
    fixed=row["independent_expected"]
    with TemporaryDirectory() as d:
        p=Path(d)
        (p/"capture").write_bytes(canonical(candidate))
        (p/"receipt").write_bytes(canonical({"scope":row["local_expected"],"sha":hashlib.sha256(canonical(candidate)).hexdigest()}))
        (p/"independent").write_bytes(canonical(fixed))
        raw=(p/"capture").read_bytes()
        got=json.loads(raw)
        receipt=json.loads((p/"receipt").read_bytes())
        trans=json.loads((p/"independent").read_bytes())
        local=got==receipt["scope"] and hashlib.sha256(raw).hexdigest()==receipt["sha"]
        accepted=local and trans["prior"]=={"source":"A","epoch":2,"tick":9} and trans["next"]==got
    return {"local_match":local,"transition_match":accepted,"actual_authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_capture_epoch_source_transition_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
