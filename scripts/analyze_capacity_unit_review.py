"""AISU-R22 original synthetic capacity metadata checks; NIST/IEC factual unit definitions in fixture."""
import json
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/capacity_unit_review.json"
FACTORS={"B":1,"MB":10**6,"MiB":2**20,"GB":10**9,"GiB":2**30}

def check(size,unit,need_bytes):
    if type(size) is not int or size < 0 or type(need_bytes) is not int or need_bytes < 0 or not isinstance(unit,str) or unit not in FACTORS:
        return None,"hold"
    nominal=size*FACTORS[unit]
    return nominal,"nominal_only_meets_toy_request" if nominal>=need_bytes else "below_toy_request"

if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=check(c["size"],c["unit"],c["need_bytes"])
        assert result==(c["expected_bytes"],c["expected"])
        print(c["id"],result)
