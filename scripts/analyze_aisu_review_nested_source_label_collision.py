import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_nested_source_label_collision_fixture.json"
def analyze(d):
    e=d["expected"];target={x["label"]:x["revision"] for x in e};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=c["rows"];labels=[unicodedata.normalize("NFKC",x["label"]) for x in rows]
        identities=[(x["source"],l) for x,l in zip(rows,labels)]
        out["normalized_label_projection"]+={l:x["revision"] for x,l in zip(rows,labels)}==target
        out["unique_normalized_label"]+=len(labels)==len(set(labels))
        out["unique_normalized_source_label"]+=len(identities)==len(set(identities))
        out["strict_ordered"]+=rows==e and len(identities)==len(set(identities))
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
