"""Original offline review, no operational claim."""
import json
from pathlib import Path
from analyze_nostr_protected_event_review import cases as protected_cases,evaluate as protected_check
from analyze_nostr_auth_challenge_shape_review import cases as challenge_cases,evaluate as challenge_check
def evaluate(r):
    p=next(x for x in protected_cases() if x["id"]==r["protected"])
    c=next(x for x in challenge_cases() if x["id"]==r["challenge"])
    return "review_only" if protected_check(p)=="review_only" and challenge_check(c)=="shape_only" else "hold"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_protected_auth_composition_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
