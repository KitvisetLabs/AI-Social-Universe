"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_relay_list_review import load as relay_load,evaluate as roles
from analyze_nostr_relay_monitor_disagreement import cases as monitor_cases,evaluate as monitor_check
def evaluate(r):
    candidates=roles(relay_load())["union_public_metadata"]
    if r["relay"] not in candidates:
        return "outside_route_roles"
    result=monitor_check(next(x for x in monitor_cases() if x["id"]==r["monitor"]))
    return {"review_candidate":"candidate_review_only","hold_disagreement":"claim_disputed"}.get(result,"candidate_unverified")

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_relay_role_monitor_composition_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
