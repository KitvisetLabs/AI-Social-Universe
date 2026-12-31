import json
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_numeric_flag_type_scope_fixture.json"
def analyze():
    counts=dict(loose_pair=0,numeric_strict=0,flag_strict=0,accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        pair=a==b
        numeric=all(all(type(x[k]) is int for k in ("n","lower","upper")) and (x["lower"],x["upper"])==(0,2) and 0<=x["n"]<2 for x in (a,b))
        flags=all(x["include_lower"] is True and x["include_upper"] is False for x in (a,b))
        for key,value in (("loose_pair",pair),("numeric_strict",numeric),("flag_strict",flags),("accepted",pair and numeric and flags)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
