"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    h=set(r["hints"])
    if "finish" in h and "more" in h:
        return "hold_malformed"
    if "auth" in h:
        return "scope_limited_auth_hint" if r["before"] is True else "hold_malformed"
    if "finish" in h:
        return "relay_stored_claim_only"
    if "more" in h:
        return "known_incomplete_claim"
    return "unknown_completeness"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_eose_scope_hint_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
