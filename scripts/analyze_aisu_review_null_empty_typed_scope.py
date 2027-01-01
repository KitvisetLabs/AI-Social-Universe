import json
from pathlib import Path

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_null_empty_typed_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        agree=c==w
        present=agree and "value" in c and "value" in w
        loose=present and c["value"]==w["value"]==0
        typed=loose and type(c["value"]) is int and type(w["value"]) is int
        out[r["id"]]=(agree,present,loose,typed)
    return out

if __name__=="__main__":
    print(analyze(load()))
