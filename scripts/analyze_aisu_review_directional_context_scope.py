import json
from pathlib import Path

EXPECTED={"edge":["a","b"],"source":["x","v1"],"destination":["y","v2"]}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_directional_context_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        agree=c==w
        edge=agree and c["edge"]==EXPECTED["edge"]
        distinct=edge and c["source"]!=c["destination"]
        out[r["id"]]=(agree,edge,distinct,distinct and c==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
