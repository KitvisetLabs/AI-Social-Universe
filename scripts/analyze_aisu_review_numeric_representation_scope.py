import json
from pathlib import Path

EXPECTED='{"n":0}'

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_numeric_representation_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        a,b=json.loads(c)["n"],json.loads(w)["n"]
        numeric=a==b==0
        typed=numeric and type(a) is int and type(b) is int
        out[r["id"]]=(c==w,numeric,typed,typed and c==w==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
