import json
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_endpoint_boolean_scope_fixture.json"
def analyze():
    counts=dict(loose_pair=0,truthiness_policy=0,equality_policy=0,strict_flags=0,accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        pair=a==b
        truth=all(bool(x["include_lower"]) and not bool(x["include_upper"]) for x in (a,b))
        eq=all(x["include_lower"]==True and x["include_upper"]==False for x in (a,b))
        strict=all(x["include_lower"] is True and x["include_upper"] is False for x in (a,b))
        for key,value in (("loose_pair",pair),("truthiness_policy",truth),("equality_policy",eq),("strict_flags",strict),("accepted",pair and strict)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
