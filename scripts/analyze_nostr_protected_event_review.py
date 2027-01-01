"""Original offline evidence fixture, no live operation."""
import json
from pathlib import Path
def evaluate(r):
    markers=[t for t in r["tags"] if t and t[0]=="-"]
    if not markers:
        return "not_protected_marker"
    if any(t!=["-"] for t in markers):
        return "hold_malformed"
    if r["embed"] is True:
        return "reject_embed"
    if r["relay_opt_in"] is not True:
        return "reject_default"
    if r["auth"]!="same":
        return "reject_author"
    return "review_only"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_protected_event_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
