import json
from decimal import Decimal
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_signed_token_declared_type_scope_fixture.json"
def analyze():
    counts=dict(pair=0,token_pair=0,declared_int_pair=0,parsed_int_pair=0,signed_pair=0,canonical_token_pair=0,accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        pair=a==b
        token=a["token"]==b["token"]
        declared=all(x["declared_type"]=="int" for x in (a,b))
        parsed=all(type(json.loads(x["token"])) is int for x in (a,b))
        signed=all(Decimal(x["token"]).is_signed() for x in (a,b))
        canonical=all(x["token"]=="-0" for x in (a,b))
        for key,value in (("pair",pair),("token_pair",token),("declared_int_pair",declared),("parsed_int_pair",parsed),
            ("signed_pair",signed),("canonical_token_pair",canonical),("accepted",pair and token and declared and parsed and signed and canonical)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
