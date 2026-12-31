import json
from pathlib import Path

EXPECTED={"label":"x","payload":{"a":1}}
REQUIRED={"label","payload"}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_missing_field_policy_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        agree=c is not None and w is not None and c==w
        local=agree and all(c.get(k)==EXPECTED[k] for k in r["required"])
        out[r["id"]]=(agree,local,local and set(r["required"])==REQUIRED and set(c)==REQUIRED)
    return out

if __name__=="__main__":
    print(analyze(load()))
