"""Original offline research fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    allowed=("LiMeiHua-Money-Infrastructure-Research","1bc49b091d91d234319670cb70585c115dc413c8","neutral_review")
    observed=(r["repo"],r["pin"],r["role"])
    return "comparative_only" if observed==allowed and r["local_scope"] is True and r["peer_hold"] is False else "hold"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/cross_project_role_pin_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
