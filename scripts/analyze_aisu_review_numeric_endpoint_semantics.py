import json
from pathlib import Path
FIXTURE = Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_numeric_endpoint_semantics_fixture.json"
def in_own(x):
    n=x["n"]
    return type(n) is int and (n>=x["lower"] if x["include_lower"] else n>x["lower"]) and (n<=x["upper"] if x["include_upper"] else n<x["upper"])
def analyze():
    counts=dict(pair=0,own=0,independent_member=0,exact_declared=0,unit=0,accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        pair=a==b
        own=all(in_own(x) for x in (a,b))
        membership=all(type(x["n"]) is int and 0<=x["n"]<2 for x in (a,b))
        declared=all((x["lower"],x["upper"])==(0,2) and x["include_lower"] is True and x["include_upper"] is False for x in (a,b))
        unit=a["unit"]==b["unit"]=="items"
        for key,value in (("pair",pair),("own",own),("independent_member",membership),("exact_declared",declared),("unit",unit),("accepted",pair and own and membership and declared and unit)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
