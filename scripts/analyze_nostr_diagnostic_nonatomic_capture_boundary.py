"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_diagnostic_final_scope_recheck import evaluate as scope
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"p";q=Path(d)/"q"
        observed=[]
        for i,(u,v) in enumerate(r["states"]):
            p.write_text(str(u));q.write_text(str(v))
            observed.append((int(p.read_text()),int(q.read_text())))
            if i==0:first=int(p.read_text())
        second=int(q.read_text())
    sequential=(first,second)==(3,3); joint=(3,3) in observed
    allowed=sequential and joint and r["window"] is True and r["permit"] is True and r["purpose"] is True
    out=scope({"change":"none","first_p":"review","final_p":"review","first_r":"r1","final_r":"r1","permit":allowed})
    return {"sequential_match":sequential,"joint_observed":joint,**out}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_nonatomic_capture_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
