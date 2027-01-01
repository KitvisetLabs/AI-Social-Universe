import json
from pathlib import Path

EXPECTED={"segments":[["a"],["b"],["c"]],"edges":[["a","b"],["b","c"]]}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_multi_boundary_manifest_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        agree=c==w
        complete=agree and sum(c["segments"],[])==sum(EXPECTED["segments"],[])
        set_match=complete and {tuple(e) for e in c["edges"]}=={tuple(e) for e in EXPECTED["edges"]}
        out[r["id"]]=(agree,complete,set_match,complete and c==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
