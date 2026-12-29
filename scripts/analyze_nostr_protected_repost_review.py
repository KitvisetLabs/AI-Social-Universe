"""Original offline evidence review, no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["protected"] is True and r["content"]!="":
        return "hold_protected_embed"
    if r["e_relay"] is not True:
        return "hold_reference"
    if (r["kind"]==6 and r["original_kind"]!=1) or (r["kind"]==16 and r["original_kind"]==1) or r["kind"] not in (6,16):
        return "hold_kind"
    if r["protected"] is not True:
        return "unprotected_shape_only"
    if r["kind"]==16 and r["coordinate"] is not True:
        return "hold_spec_conflict"
    return "reference_shape_only"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_protected_repost_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)

