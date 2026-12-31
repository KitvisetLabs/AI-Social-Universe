import json
import math
from decimal import Decimal
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_signed_zero_witness_scope_fixture.json"
CANON='{"n":-0}'
def analyze():
    counts=dict(loose_pair=0,raw_pair=0,default_negative_pair=0,float_negative_pair=0,decimal_negative_pair=0,canonical_pair=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        raw=[c["candidate"],c["witness"]]
        default=[json.loads(x)["n"] for x in raw]
        fl=[json.loads(x,parse_int=float,parse_float=float)["n"] for x in raw]
        dec=[json.loads(x,parse_int=Decimal,parse_float=Decimal)["n"] for x in raw]
        for key,value in (("loose_pair",default[0]==default[1]==0),("raw_pair",raw[0]==raw[1]),
            ("default_negative_pair",all(math.copysign(1,x)<0 for x in default)),
            ("float_negative_pair",all(math.copysign(1,x)<0 for x in fl)),
            ("decimal_negative_pair",all(x.is_signed() for x in dec)),
            ("canonical_pair",raw[0]==raw[1]==CANON)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
