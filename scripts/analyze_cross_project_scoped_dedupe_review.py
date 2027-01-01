"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import re
def evaluate(r):
    seen={}
    for context,role,event,ts in r["records"]:
        if not isinstance(context,str) or not re.fullmatch(r"fixture-[A-Za-z0-9_-]{1,64}",context) or not isinstance(event,str) or not re.fullmatch(r"fixture-[A-Za-z0-9_-]{1,64}",event) or role!="review" or type(ts) is not int or ts<0:
            return "hold_invalid"
        key=(context,role,event)
        if key in seen:
            return "hold_duplicate" if seen[key]==ts else "hold_conflict"
        seen[key]=ts
    return "two_scope_markers" if len(seen)==2 else "review_only"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/cross_project_scoped_dedupe_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
