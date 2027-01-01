"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_diagnostic_nonatomic_capture_boundary import evaluate as capture
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"window"
        if r["window"] is not None:p.write_text(r["window"],encoding="utf-8")
        valid=p.exists() and p.read_text(encoding="utf-8")=="w2"
        out=capture({"states":r["states"],"window":valid,"permit":r["permit"],"purpose":True})
    return {k:out[k] for k in ("public","review_diagnostic")}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_static_window_capture_adverse_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
