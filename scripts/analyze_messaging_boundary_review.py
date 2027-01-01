"""AISU-R23 independent synthetic checklist markers; not cryptography or actual message handling."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/messaging_boundary_review.json"
def classify(v):
    if (type(v.get("rumor_kind")) is int and v["rumor_kind"]==14 and v.get("rumor_signed") is False and type(v.get("seal_kind")) is int and v["seal_kind"]==13 and v.get("seal_tags_empty") is True and v.get("same_author_marked") is True and type(v.get("outer_kind")) is int and v["outer_kind"]==1059 and v.get("recipient_relay_list_marked") is True and v.get("distinct_recipient_wrap_marked") is True and v.get("public_projection") is False):
        return "shape_marked_not_secure"
    return "hold"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for id,changes,expected in d["cases"]:
        result=classify(d["base"]|changes)
        assert result==expected
        print(id,result)
