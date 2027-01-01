import json
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_token_whitespace_scope_fixture.json"
def parsed(x):
    try:
        return type(json.loads(x)) is int and json.loads(x)==0
    except (ValueError,TypeError):
        return False
def analyze():
    counts=dict(raw_pair=0,strip_canonical_pair=0,parser_int_pair=0,canonical_pair=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        for key,value in (("raw_pair",a==b),("strip_canonical_pair",a.strip()==b.strip()=="-0"),
            ("parser_int_pair",parsed(a) and parsed(b)),("canonical_pair",a==b=="-0")):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
