import json
from pathlib import Path

EXPECTED=["s1","s2","s3"]
SCOPES={"full":"full","prefix_expected":"prefix","co_truncated":"full","co_relabel":"full","overlong":"full","missing":"full"}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_prefix_completion_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        if c is None or w is None:
            out[r["id"]]=(False,False,False)
            continue
        agree=c==w
        target=EXPECTED if r["mode"]=="full" else EXPECTED[:2]
        local=agree and c==target
        out[r["id"]]=(agree,local,local and r["mode"]==SCOPES[r["id"]])
    return out

if __name__=="__main__":
    print(analyze(load()))
