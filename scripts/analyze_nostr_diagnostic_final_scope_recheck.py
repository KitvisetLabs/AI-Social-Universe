"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_diagnostic_file_recheck_boundary import evaluate as file_recheck
from analyze_nostr_diagnostic_purpose_scope_boundary import evaluate as purpose
def evaluate(r):
    rec=r["first_r"]==r["final_r"]=="r1"
    evidence=file_recheck({"change":r["change"],"recipient":rec})
    allowed=evidence["review_diagnostic"]=="category_only" and r["permit"] is True
    return purpose({"granted":r["first_p"],"request":r["final_p"],"consent":allowed,"current":allowed})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_final_scope_recheck_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
