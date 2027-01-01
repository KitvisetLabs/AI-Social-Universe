"""Original offline research fixture; no operational claim."""
import json
from pathlib import Path
def evaluate(r):
    fields={"id","state","scope","real_transfer","identity_verified","retry_authorized","expect"}
    if set(r)!=fields or r["scope"]!="local_synthetic_snapshot" or any(r[k] is not False for k in ("real_transfer","identity_verified","retry_authorized")):
        return "hold"
    return {"fixture-shape-consistent":"local_shape_only","empty-fixture-store":"local_empty_only"}.get(r["state"],"hold")

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/lm_aisu_aggregate_status_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
