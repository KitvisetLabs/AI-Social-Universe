"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_diagnostic_purpose_scope_boundary import evaluate as purpose
def evaluate(r):
    match=(r["grant_endpoint"]==r["request_endpoint"]=="local" and r["grant_recipient"] is not None and r["grant_recipient"]==r["request_recipient"])
    return purpose({"granted":"review","request":"review","consent":match,"current":r["current"]})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_recipient_endpoint_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
