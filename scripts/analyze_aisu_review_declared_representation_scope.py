import json
from pathlib import Path

EXPECTED='{"label":"x","version":1}'
MODES={"raw_exact":"raw","semantic_reordered":"semantic","co_downgrade":"raw","raw_reordered":"raw","duplicate_key":"semantic","raw_missing":"raw"}

def strict(pairs):
    d={}
    for k,v in pairs:
        if k in d:
            raise ValueError("duplicate key")
        d[k]=v
    return d

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_declared_representation_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        if c is None or w is None:
            out[r["id"]]=(False,False)
            continue
        try:
            semantic=json.loads(c,object_pairs_hook=strict)==json.loads(w,object_pairs_hook=strict)==json.loads(EXPECTED)
        except ValueError:
            semantic=False
        local=semantic and (r["mode"]=="semantic" or c==w==EXPECTED)
        out[r["id"]]=(local,local and r["mode"]==MODES[r["id"]])
    return out

if __name__=="__main__":
    print(analyze(load()))
