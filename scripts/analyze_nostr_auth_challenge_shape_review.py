"""Original offline evidence review; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    if r["kind"]!=22242 or r["connected"] is not True or not r["current"] or r["current"]!=r["event"] or not r["relay"] or r["relay"]!=r["event_relay"]:
        return "hold"
    return "shape_only" if abs(r["now"]-r["time"])<=600 else "hold"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_auth_challenge_shape_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
