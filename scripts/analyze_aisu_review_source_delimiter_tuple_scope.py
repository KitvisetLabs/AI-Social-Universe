import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_source_delimiter_tuple_scope_fixture.json"
def analyze(d):
    e=[tuple(x) for x in d["expected"]];target={"|".join(x) for x in e};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        raw=[tuple(x) for x in c["rows"]];joined=["|".join(x) for x in raw]
        out["joined_set"]+=set(joined)==target
        out["tuple_set"]+=set(raw)==set(e)
        out["unique_join"]+=len(set(joined))==len(joined)
        out["unique_tuple"]+=len(set(raw))==len(raw)
        out["strict_ordered"]+=raw==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
