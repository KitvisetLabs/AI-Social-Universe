import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_json_trailing_duplicate_scope_fixture.json"
def unique_names(pairs):
    if len({k for k,v in pairs})!=len(pairs):raise ValueError("duplicate")
    return dict(pairs)
def analyze(d):
    e=json.loads(d["expected_raw"]);out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        raw=c["raw"]
        try:out["prefix_match"]+=json.JSONDecoder().raw_decode(raw.lstrip())[0]==e
        except ValueError:pass
        try:out["full_default_match"]+=json.loads(raw)==e
        except ValueError:pass
        try:json.loads(raw,object_pairs_hook=unique_names);out["unique_full_parse"]+=1
        except ValueError:pass
        out["exact_raw"]+=raw==d["expected_raw"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
