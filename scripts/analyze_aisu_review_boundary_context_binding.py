import json
from pathlib import Path

EXPECTED={"edges":[["a","b"],["b","c"]],"contexts":["w1","w2"]}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_boundary_context_binding_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        agree=c==w
        edges=agree and c["edges"]==EXPECTED["edges"]
        contexts=edges and all(x is not None for x in c["contexts"]) and len(set(c["contexts"]))==len(c["contexts"])
        out[r["id"]]=(agree,edges,contexts,contexts and c==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
