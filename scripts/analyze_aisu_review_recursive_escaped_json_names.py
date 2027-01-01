import json,re
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_recursive_escaped_json_names_fixture.json"
def unique_names(pairs):
    if len({k for k,v in pairs})!=len(pairs):raise ValueError("duplicate")
    return dict(pairs)
def analyze(d):
    target=json.loads(d["expected_raw"]);out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        raw=c["raw"]
        out["default_match"]+=json.loads(raw)==target
        # Deliberately toy lexical baseline: global token spelling, not a JSON grammar.
        keys=re.findall(r'"((?:[^"\\]|\\.)*)"\s*:',raw)
        out["raw_global_lexical_unique"]+=len(keys)==len(set(keys))
        try:json.loads(raw,object_pairs_hook=unique_names);out["recursive_decoded_unique"]+=1
        except ValueError:pass
        out["exact_raw"]+=raw==d["expected_raw"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
