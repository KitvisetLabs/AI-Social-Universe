"""AISU-R25 public model card declaration preflight, not rights or OSI certification."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/model_license_review.json"
def classify(record):
    a,b=record.get("declared"),record.get("publisher")
    if not isinstance(a,str) or not isinstance(b,str) or a!=b:
        return "hold_missing_or_conflicting_label"
    if record.get("license_page_accessed") is not True:
        return "hold_license_page_unavailable"
    return "label_concordance_not_use_approval"

def family_uniform(records):
    return len({r.get("declared") for r in records})==1 and all(r.get("declared") is not None for r in records)

if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    assert not family_uniform(d["records"])
    for r in d["records"]:
        print(r["id"],r["declared"],classify(r))
