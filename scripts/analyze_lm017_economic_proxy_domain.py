"""Original offline research fixture. No operational or empirical claim."""
import json
from pathlib import Path
from fractions import Fraction
def evaluate(r):
    h,d,s = r["h"],r["d"],r["s"]
    if type(h) is not int or type(d) is not int or h<=0 or d<0 or s is None or r["unit"]!="TESTcredits":
        return None
    try:
        loss=Fraction(s)
    except (ValueError,ZeroDivisionError,TypeError):
        return None
    return str(Fraction(h*d)/loss) if 0<loss<=1 else None

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/lm017_economic_proxy_domain_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
