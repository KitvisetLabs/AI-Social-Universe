"""Original offline research fixture, no live activity."""
import json
from pathlib import Path
def evaluate(r):
    a,b=r["a"],r["b"]
    if type(a) is not int or type(b) is not int or min(a,b)<0 or r["scope_same"] is not True or r["complete"] is not True or r["approx"] is not False:
        return None
    return [max(a,b),a+b]
def merge_registers(a,b,filter_scope_same):
    if filter_scope_same is not True or len(a)!=256 or len(b)!=256:
        return None
    return bytes(max(x,y) for x,y in zip(a,b))

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_count_overlap_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
