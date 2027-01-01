"""R27 static deletion-request evidence-marker fixture, not a deletion or permission implementation."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/deletion_replica_review.json"
def classify(c):
    if c.get("author_marked") is not True or c.get("signature_marked") is not True or type(c.get("target_kind")) is not int or c["target_kind"]!=1:
        return "hold"
    return "request_shape_marked_no_erasure_claim"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=classify(c)
        assert result==c["expected"]
        print(c["id"],result)
