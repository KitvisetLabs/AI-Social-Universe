import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_matrix_namespace_alias_scope_fixture.json"
def analyze(d):
    e=d["expected"];target={tuple(r[:3]):r[3] for r in e};out={k:0 for k in d["expected_counts"]}
    def norm(r):return (unicodedata.normalize("NFKC",r[0]).casefold(),r[1],r[2])
    normalized={norm(r):r[3] for r in e}
    for c in d["cases"]:
        rows=c["rows"];keys=[norm(r) for r in rows];exact={tuple(r[:3]):r[3] for r in rows}
        out["normalized_last_wins"]+={norm(r):r[3] for r in rows}==normalized
        out["exact_context_map"]+=exact==target
        out["normalized_unique"]+=len(keys)==len(set(keys))
        out["strict_map"]+=exact==target and len(rows)==len(target)
        out["exact_order"]+=rows==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
