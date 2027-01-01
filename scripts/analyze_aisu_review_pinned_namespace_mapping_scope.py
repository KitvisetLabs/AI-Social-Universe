import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_pinned_namespace_mapping_scope_fixture.json"
def analyze(d):
    e=d["expected_mapping"];target={tuple(r[:3]):r[3] for r in d["expected_rows"]};out={k:0 for k in d["expected_counts"]}
    def resolve(rows,m):
        if any(r[0] not in m for r in rows):return None,False
        keys=[(m[r[0]],r[1],r[2]) for r in rows]
        return {k:r[3] for k,r in zip(keys,rows)},len(keys)==len(set(keys))
    for c in d["cases"]:
        own,_=resolve(c["rows"],c["mapping"]);ind,u=resolve(c["rows"],e);decl=c["mapping"]==e
        out["self_projection"]+=own==target;out["independent_projection"]+=ind==target;out["independent_resolved_unique"]+=u;out["declaration_exact"]+=decl
        out["strict_policy"]+=decl and u and ind==target
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
