"""AISU R32 static custom content metadata evidence markers, not WP implementation."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/custom_type_meta_review.json"
def classify(c):
    required=("type_rest","support_custom_fields","meta_rest","public_intent","actual_permission_review_marked")
    if any(c.get(x) is not True for x in required) or not isinstance(c.get("subtype"),str) or c.get("subtype")!=c.get("target_type"):
        return "hold"
    if c.get("field_type")=="array" and c.get("array_schema_marked") is not True:
        return "hold"
    return "config_markers_only_not_publication"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for id,change,expected in d["cases"]:
        r=classify(d["base"]|change); assert r==expected; print(id,r)
