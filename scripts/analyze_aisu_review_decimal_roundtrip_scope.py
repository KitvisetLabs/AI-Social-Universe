import json
from decimal import Decimal
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_decimal_roundtrip_scope_fixture.json"
CANON='{"n":1}'
def analyze():
    counts=dict(float_target=0,decimal_target=0,float_roundtrip=0,decimal_roundtrip=0,canonical_bytes=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        raw=c["raw"]
        fl=json.loads(raw,parse_int=float,parse_float=float)["n"]
        dec=json.loads(raw,parse_int=Decimal,parse_float=Decimal)["n"]
        fl_raw='{"n":'+str(fl)+'}'
        dec_raw='{"n":'+str(dec)+'}'
        for key,value in (("float_target",fl==1),("decimal_target",dec==1),("float_roundtrip",fl_raw==raw),
                          ("decimal_roundtrip",dec_raw==raw),("canonical_bytes",raw==CANON)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
