"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_diagnostic_sequential_purpose_scope import evaluate as sequential
def evaluate(r):
    allowed=r["scope"]==["sequential","reviewer","offline"] and r["current"] is True and r["source"] is True
    count=0
    if allowed:
        count=sequential({"purpose":"sequential","states":[[3,2],[2,2],[2,3]],"witness":"w2","source":True})["read_count"]
    return {"public":{"status":"hold","authority":False},"private_test_reads":count}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_review_exact_tuple_zero_read_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
