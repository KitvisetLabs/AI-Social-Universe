"""R29 synthetic revision metadata, never access/export authorization."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/revision_provenance_review.json"
def key(c):
    if not isinstance(c.get("host"),str) or not c["host"] or c.get("edit_parent_marked") is not True:
        return None
    if any(type(c.get(x)) is not int or c[x]<=0 for x in ("route_parent","parent","revision")) or c["route_parent"]!=c["parent"]:
        return None
    return [c["host"],c["parent"],c["revision"]]
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=key(c); assert result==c["expected"]; print(c["id"],result)
