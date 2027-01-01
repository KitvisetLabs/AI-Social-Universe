"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_review_revocation_persistence import evaluate as persisted
def evaluate(r):
    ticks=r["ticks"]; expected=r["expected"]
    match=(r["ordinals"]==[1,2,3] and expected is not None and len(ticks)==3 and all(type(x) is int for x in ticks+expected) and ticks==expected and ticks[0]<ticks[1]<ticks[2])
    base=persisted({"local_rev":"a","external_rev":"a","permit":True,"final":r["final"]})
    return {"state":"review_only" if match and base["state"]=="review_only" else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_review_time_content_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
