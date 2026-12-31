import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_missing_null_context_scope_fixture.json"
def analyze(d):
    e=d["expected_context"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        f=c["fields"]
        loose=f.get("document",e["document"])==e["document"] and f.get("annotation")==e["annotation"]
        keys=set(f)==set(e)
        explicit="annotation" in f and f["annotation"] is None
        doc="document" in f and type(f["document"]) is str and f["document"]==e["document"]
        out["loose_defaults"]+=loose;out["exact_keys"]+=keys
        out["explicit_null"]+=explicit;out["exact_document"]+=doc
        out["strict_all"]+=keys and explicit and doc
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected_counts"],r
    print(r)
