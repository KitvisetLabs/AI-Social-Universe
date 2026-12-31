import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_matrix_duplicate_rows_fixture.json"
def analyze(d):
    e=d["expected"];target={tuple(x[:2]):tuple(x[2:]) for x in e};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=c["rows"];pairs=[tuple(x[:2]) for x in rows];m={tuple(x[:2]):tuple(x[2:]) for x in rows};unique=len(set(pairs))==len(pairs)
        out["last_wins_map"]+=m==target;out["unique_pairs"]+=unique
        out["strict_unique_matrix"]+=unique and m==target;out["exact_order"]+=rows==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
