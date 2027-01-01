"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_diagnostic_minimum_disclosure_boundary import evaluate as minimum
def evaluate(r):
    approved=r["consent"] is True and r["current"] is True and r["request"]==r["granted"]=="review"
    return minimum({"role":"reviewer","scope":"b","consent":approved})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_purpose_scope_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
