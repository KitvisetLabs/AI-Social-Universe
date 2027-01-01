import json
from decimal import Decimal
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_large_integer_exact_scope_fixture.json"
TARGET=9007199254740993
def analyze():
    counts=dict(raw_pair=0,binary64_equal=0,decimal_equal=0,strict_int_equal=0,accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        raw=[c["candidate"],c["witness"]]
        values=[json.loads(x)["n"] for x in raw]
        decimals=[json.loads(x,parse_float=Decimal)["n"] for x in raw]
        pair=raw[0]==raw[1]
        binary=all(float(x)==float(TARGET) for x in values)
        exact=all(x==TARGET for x in decimals)
        strict=all(type(x) is int and x==TARGET for x in values)
        for key,value in (("raw_pair",pair),("binary64_equal",binary),("decimal_equal",exact),("strict_int_equal",strict),("accepted",pair and strict)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
