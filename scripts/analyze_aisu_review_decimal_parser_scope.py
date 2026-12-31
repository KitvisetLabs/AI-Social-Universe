import json
from decimal import Decimal
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_decimal_parser_scope_fixture.json"
def analyze():
    counts=dict(raw_pair=0,float_member=0,decimal_member=0,strict_int=0,accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        raw=[c["candidate"],c["witness"]]
        a,b=[json.loads(x) for x in raw]
        da,db=[json.loads(x,parse_float=Decimal) for x in raw]
        pair=raw[0]==raw[1]
        member=all(0<=x["n"]<2 for x in (a,b))
        exact=all(0<=x["n"]<2 for x in (da,db))
        strict=all(type(x["n"]) is int and 0<=x["n"]<2 for x in (a,b))
        for key,value in (("raw_pair",pair),("float_member",member),("decimal_member",exact),("strict_int",strict),("accepted",pair and strict)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
