"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    seen=set(r["first"])
    unseen=[]
    for event,timestamp in r["events"]:
        if timestamp<=r["until"] and event not in seen:
            unseen.append(event)
            seen.add(event)
    return unseen

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_page_tie_boundary_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
