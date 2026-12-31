"""Original synthetic lifecycle manifest control, not authorization."""
import hashlib,json
from pathlib import Path
from tempfile import TemporaryDirectory

def encode(x): return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def digest(x): return hashlib.sha256(x).hexdigest()
def evaluate(r):
    fixed=[{"rev":2,"src":"A","kind":"prior"},{"rev":3,"src":"A","kind":"revocation"},{"rev":3,"src":"B","kind":"receipt"}]
    with TemporaryDirectory() as d:
        p=Path(d)
        for k in ("candidate","witness"):
            (p/k).write_bytes(encode(r[k]))
        raw=(p/"candidate").read_bytes()
        w=(p/"witness").read_bytes()
        candidate=json.loads(raw)
        pair=raw==w
        endpoints=candidate[0]==fixed[0] and candidate[-1]==fixed[-1]
        accepted=pair and digest(raw)==digest(encode(fixed))
    return {"pair":pair,"endpoint_match":endpoints,"manifest_match":accepted,"actual_authority":False}
def cases(): return json.loads((Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_membership_event_manifest_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for r in cases():
        result=evaluate(r)
        assert result==r["expected"],(r["id"],result)
        print(r["id"],result)
