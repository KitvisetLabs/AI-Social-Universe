import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_nested_duplicate_label_scope_fixture.json"
def analyze(d):
    e=d["expected"];target={x["label"]:x["revision"] for x in e};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=c["rows"]
        labels=[x["label"] for x in rows]
        raw={x["label"]:x["revision"] for x in rows}
        norm={unicodedata.normalize("NFKC",x["label"]):x["revision"] for x in rows}
        unique=len(labels)==len(set(labels))
        out["last_wins_match"]+=raw==target;out["normalized_last_wins_match"]+=norm==target;out["unique_raw"]+=unique
        out["strict_ordered"]+=unique and rows==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected_counts"],r
    print(r)
