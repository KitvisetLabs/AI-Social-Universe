"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import os
from tempfile import TemporaryDirectory
from analyze_nostr_restore_terminal_identity_recheck import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    with TemporaryDirectory() as d:
        p=Path(d)/"terminal"
        p.write_bytes(b"v2")
        with p.open("rb") as handle:
            original=os.fstat(handle.fileno())
            first=handle.read()
            if r["replace"] is True:
                q=Path(d)/"replacement"
                q.write_bytes(b"v2")
                q.replace(p)
            current=p.stat()
            last=p.read_bytes()
            if (original.st_dev,original.st_ino)!=(current.st_dev,current.st_ino) or first!=last or last!=b"v2":
                return hold
    return prior({"alias_after":False,"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_terminal_same_bytes_inode_replacement_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
