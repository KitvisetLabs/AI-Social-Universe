"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_diagnostic_static_window_capture_adverse import evaluate as capture
def evaluate(r):
    a,b=r["source"],r["peer"]
    valid=a is not None and b is not None and a[0]<a[1] and b[0]<b[1] and max(a[0],b[0])<min(a[1],b[1])
    permitted=valid and r["witness"] is True and r["permit"] is True
    states=[[3,3]] if r["joint"] is True else [[3,2],[2,2],[2,3]]
    return capture({"states":states,"window":"w2" if permitted else None,"permit":permitted})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_window_overlap_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
