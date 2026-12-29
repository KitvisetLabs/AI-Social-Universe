"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import os
from tempfile import TemporaryDirectory
from analyze_nostr_restore_independent_marker_identity import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    with TemporaryDirectory() as d:
        p,q=Path(d)/"receipt",Path(d)/"terminal"
        p.write_bytes(b"v2")
        q.write_bytes(b"v2")
        if p.samefile(q):
            return hold
        if r["alias_after"] is True:
            q.unlink()
            os.link(p,q)
        if p.samefile(q) or p.read_bytes()!=b"v2" or q.read_bytes()!=b"v2":
            return hold
    return prior({"initial":"v2","recovered":"v2","floor":"v2","shared_inode":False,"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_restore_terminal_identity_recheck_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
