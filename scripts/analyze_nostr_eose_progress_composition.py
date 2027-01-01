"""Original offline evidence review; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_eose_scope_hint_review import cases as hints,evaluate as check_hint
from analyze_nostr_page_progress_scope_review import cases as pages,evaluate as check_page
def evaluate(r):
    h=check_hint(next(x for x in hints() if x["id"]==r["hint"]))
    p=check_page(next(x for x in pages() if x["id"]==r["page"]))
    if h in ("hold_malformed","scope_limited_auth_hint") or p.startswith("hold"):
        return "hold"
    if h=="relay_stored_claim_only" and p=="relay_scope_finish_only":
        return "relay_scope_claim_only"
    if p=="new_markers_only":
        return "new_markers_incomplete" if h=="known_incomplete_claim" else "new_markers_unknown"
    return "hold"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_eose_progress_composition_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
