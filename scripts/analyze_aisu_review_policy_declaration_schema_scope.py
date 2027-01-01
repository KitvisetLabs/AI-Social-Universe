import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_policy_declaration_schema_scope_fixture.json"
def analyze(d):
    target=dict(d["expected"]);out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        raw=c["pairs"];m=dict(raw)
        norm={unicodedata.normalize("NFKC",k):unicodedata.normalize("NFKC",v) if type(v) is str else v for k,v in raw}
        keys=[k for k,v in raw]
        unique_exact=len(keys)==len(set(keys)) and set(keys)==set(target)
        out["last_wins_match"]+=m==target
        out["nfkc_last_wins_match"]+=norm==target
        out["unique_exact_keys"]+=unique_exact
        out["strict_declared_map"]+=unique_exact and all(type(v) is str for v in m.values()) and m==target
        out["strict_raw_order"]+=raw==d["expected"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
