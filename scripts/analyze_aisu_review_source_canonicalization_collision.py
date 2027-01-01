import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_source_canonicalization_collision_fixture.json"
def analyze(d):
    e=[(x["source"],x["label"]) for x in d["expected"]];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        raw=[tuple(x) for x in c["rows"]]
        norm=[tuple(unicodedata.normalize("NFKC",v) for v in x) for x in raw]
        out["canonical_pair_set"]+=set(norm)==set(e)
        out["unique_raw_pair"]+=len(set(raw))==len(raw)
        out["unique_canonical_pair"]+=len(set(norm))==len(norm)
        out["raw_source_set"]+={x[0] for x in raw}=={x[0] for x in e}
        out["strict_ordered"]+=raw==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
