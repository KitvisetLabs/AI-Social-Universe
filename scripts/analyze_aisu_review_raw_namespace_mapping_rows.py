import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_raw_namespace_mapping_rows_fixture.json"
def analyze(d):
    e=d["expected"];target=dict(e);out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=c["rows"];m=dict(rows);keys=[r[0] for r in rows];typed=all(type(v) is str for r in rows for v in r);unique=len(keys)==len(set(keys)) and set(keys)==set(target)
        out["last_wins"]+=m==target;out["exact_unique_keys"]+=unique;out["typed_strings"]+=typed
        out["strict_map"]+=unique and typed and m==target;out["exact_order"]+=rows==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
