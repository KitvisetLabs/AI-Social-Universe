"""R28 synthetic pagination snapshots; no WordPress API access."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/pagination_consistency_review.json"
def analyze(a,b):
    pages=a[:2]+b[2:4]
    if len(a)!=len(b): status="header_count_changed"
    elif len(set(pages))!=len(pages): status="duplicate_and_missing"
    elif set(pages)!=set(a): status="unique_but_baseline_changed"
    else: status="baseline_exact_in_fixture"
    return pages,status
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=analyze(c["before"],c["after"]); assert result==(c["expected_pages"],c["expected"]); print(c["id"],result)
