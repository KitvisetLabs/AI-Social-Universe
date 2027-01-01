"""Original offline research fixture, not empirical approval."""
import json
from pathlib import Path
def evaluate(r):
    e=r["expiration"]
    if not e:
        return "no_expiration_marker"
    if len(e)!=1 or not e[0].isascii() or not e[0].isdigit():
        return "hold_format"
    if int(e[0])<=r["now"]:
        return "ignore_expired"
    if r["supports"] is not True:
        return "hold_unsupported"
    return "unexpired_shape"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_expiring_listing_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
