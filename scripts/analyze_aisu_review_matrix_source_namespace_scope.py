import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_matrix_source_namespace_scope_fixture.json"
def analyze(d):
    e=d["expected"];target={tuple(r[:3]):r[3] for r in e};pair={tuple(r[1:3]):r[3] for r in e};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=c["rows"];keys=[tuple(r[:3]) for r in rows];m={tuple(r[:3]):r[3] for r in rows};typed=all(type(r[0]) is str and type(r[1]) is int and type(r[2]) is int for r in rows);unique=len(keys)==len(set(keys))
        out["pair_only_map"]+={tuple(r[1:3]):r[3] for r in rows}==pair;out["context_map"]+=m==target;out["typed_unique"]+=typed and unique
        out["strict_context"]+=typed and unique and m==target;out["exact_order"]+=typed and rows==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
