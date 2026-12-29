"""Original offline fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    ok=(r["anchor"] is True and r["permit"] is True and r["saved"]==r["expected"] and r["seen"].count(r["saved"])==1)
    return {"state":"review_only" if ok else "hold","authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_local_review_challenge_replay_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
