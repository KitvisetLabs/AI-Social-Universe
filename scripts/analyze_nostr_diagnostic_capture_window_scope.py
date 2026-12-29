"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_diagnostic_nonatomic_capture_boundary import evaluate as capture
def evaluate(r):
    ok=r["expected"]=="w2" and r["source"]==r["peer"]==r["expected"] and r["independent"] is True and r["permit"] is True
    if not ok:return {"public":{"status":"hold","authority":False},"review_diagnostic":None}
    result=capture({"states":[[3,3]],"window":True,"permit":True,"purpose":True})
    return {k:result[k] for k in ("public","review_diagnostic")}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_capture_window_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
