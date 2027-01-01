import json
from pathlib import Path

EXPECTED=[["old-a","new-a"],["old-b","new-b"]]
# Scope is independent of the candidate's declared mode.
MODE={"ordered_exact":"ordered","ordered_reversed":"ordered","unordered_reversed":"unordered","co_mode_downgrade":"ordered","wrong_mapping":"ordered","missing":"ordered"}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_ordered_manifest_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        if c is None or w is None:
            out[r["id"]]=(False,False)
            continue
        def match(a,b,mode):
            return a==b if mode=="ordered" else len(a)==len(b) and sorted(a)==sorted(b)
        local=match(c,w,r["mode"]) and match(c,EXPECTED,r["mode"])
        independent=r["mode"]==MODE[r["id"]] and local
        out[r["id"]]=(local,independent)
    return out

if __name__=="__main__":
    print(analyze(load()))
