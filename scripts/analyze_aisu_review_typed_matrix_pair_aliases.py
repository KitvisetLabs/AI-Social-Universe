import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_typed_matrix_pair_aliases_fixture.json"
def analyze(d):
    e=d["expected"];target={tuple(r[:2]):r[2] for r in e};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=c["rows"];pairs=[tuple(r[:2]) for r in rows];m={tuple(r[:2]):r[2] for r in rows}
        loose=m==target;unique=len(set(pairs))==len(pairs);typed=all(type(v) is int for p in pairs for v in p)
        out["loose_map"]+=loose;out["unique_loose_pairs"]+=unique;out["typed_int_pairs"]+=typed
        out["strict_unique_map"]+=loose and unique and typed;out["exact_order"]+=typed and rows==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
