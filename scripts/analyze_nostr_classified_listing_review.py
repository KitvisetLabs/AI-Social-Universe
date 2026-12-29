"""Original offline research fixture; no operational or empirical claim."""
import json
from pathlib import Path
from decimal import Decimal, InvalidOperation
def evaluate(r):
    if r["kind"]==30403:
        return "draft_hold"
    if r["kind"]!=30402:
        return "hold"
    tags={}
    for t in r["tags"]:
        if t[0] in ("d","title","price","status"):
            if t[0] in tags:
                return "hold"
            tags[t[0]]=t[1:]
    if any(not tags.get(k) or len(tags[k])!=1 or not tags[k][0] for k in ("d","title","status")):
        return "hold"
    p=tags.get("price",[])
    if len(p) not in (2,3) or not (p[1].isascii() and p[1].isalpha() and len(p[1])==3):
        return "hold"
    try:
        amount=Decimal(p[0])
        if not amount.is_finite() or amount<0:
            return "hold"
    except InvalidOperation:
        return "hold"
    return {"active":"listing_shape_only","sold":"sold_marker_only"}.get(tags["status"][0],"hold")

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_classified_listing_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
