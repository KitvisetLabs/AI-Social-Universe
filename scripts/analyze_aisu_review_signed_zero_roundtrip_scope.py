import json
import math
from decimal import Decimal
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_signed_zero_roundtrip_scope_fixture.json"
CANON='{"n":0}'
def analyze():
    counts=dict(loose_zero=0,strict_int=0,default_negative_sign=0,float_negative_sign=0,decimal_negative_sign=0,default_roundtrip=0,float_roundtrip=0,decimal_roundtrip=0,canonical_bytes=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        raw=c["raw"]
        default=json.loads(raw)["n"]
        fl=json.loads(raw,parse_int=float,parse_float=float)["n"]
        dec=json.loads(raw,parse_int=Decimal,parse_float=Decimal)["n"]
        for key,value in (("loose_zero",default==0),("strict_int",type(default) is int),("default_negative_sign",math.copysign(1,default)<0),
            ("float_negative_sign",math.copysign(1,fl)<0),("decimal_negative_sign",dec.is_signed()),
            ("default_roundtrip",'{"n":'+str(default)+'}'==raw),("float_roundtrip",'{"n":'+str(fl)+'}'==raw),
            ("decimal_roundtrip",'{"n":'+str(dec)+'}'==raw),("canonical_bytes",raw==CANON)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
