"""Original offline research fixture; no operational or empirical claim."""
import json
from pathlib import Path
from analyze_nostr_classified_listing_review import cases as listings, evaluate as listing_status
from analyze_nostr_expiring_listing_review import cases as expiries, evaluate as expiry_status
def evaluate(r):
    l=next(x for x in listings() if x["id"]==r["listing"])
    e=next(x for x in expiries() if x["id"]==r["expiry"])
    return "shape_only" if listing_status(l)=="listing_shape_only" and expiry_status(e) in ("unexpired_shape","no_expiration_marker") else "hold"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_offer_temporal_composition_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
