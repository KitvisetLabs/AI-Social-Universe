"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import os
from tempfile import TemporaryDirectory
from analyze_nostr_version_marker_restore_scope import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    with TemporaryDirectory() as d:
        p,q=Path(d)/"receipt",Path(d)/"terminal"
        p.write_bytes(r["recovered"].encode("utf-8"))
        if r["shared_inode"] is True:
            os.link(p,q)
        else:
            q.write_bytes(r["floor"].encode("utf-8"))
        if p.samefile(q) or p.read_bytes()!=b"v2" or q.read_bytes()!=b"v2" or r["initial"]!="v2":
            return hold
    return prior({"initial":r["initial"],"recovered":r["recovered"],"floor":r["floor"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_restore_independent_marker_identity_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
