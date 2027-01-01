"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_versioned_review_terminal_floor_scope import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True or any(type(r[k]) is not str for k in ("initial","recovered","floor")):
        return hold
    with TemporaryDirectory() as d:
        path=Path(d)/"marker"
        path.write_bytes(r["initial"].encode("utf-8"))
        first=path.read_bytes()
        replacement=Path(d)/"replacement"
        replacement.write_bytes(r["recovered"].encode("utf-8"))
        replacement.replace(path)
        last=path.read_bytes()
        w=Path(d)/"terminal"
        w.write_bytes(r["floor"].encode("utf-8"))
        floor=w.read_bytes()
    if [first,last,floor]!=[b"v2"]*3:
        return hold
    return prior({"producer":"v2","observer":"v2","floor":"v2","current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_version_marker_restore_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
