import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_annotation_empty_collection_scope_fixture.json"
def analyze(d):
    out={k:0 for k in d["expected_counts"]}
    assert d["expected"]=={"annotations":[]}
    for c in d["cases"]:
        f=c["fields"];a=f.get("annotations")
        out["falsy_default"]+=not a
        out["present"]+="annotations" in f
        out["array_type"]+=type(a) is list
        out["explicit_empty_array"]+=set(f)=={"annotations"} and type(a) is list and a==[]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected_counts"],r
    print(r)
