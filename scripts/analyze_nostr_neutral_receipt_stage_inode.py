"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import os
from analyze_nostr_neutral_receipt_partial_write import FIXED
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"stage"
        p.write_bytes(b"expected")
        with p.open("rb") as f:
            initial=os.fstat(f.fileno())
            if r["mode"]=="replace":
                q=Path(d)/"new"
                q.write_bytes(b"expected")
                q.replace(p)
            elif r["mode"]=="rewrite":
                p.write_bytes(b"expected")
            terminal=p.stat()
            same_file=(initial.st_dev,initial.st_ino)==(terminal.st_dev,terminal.st_ino)
            same_bytes=f.read()==p.read_bytes()==b"expected"
        output=Path(d)/"receipt"
        if same_file and same_bytes:
            output.write_bytes(FIXED)
        return {"same_bytes":same_bytes,"same_file":same_file,"published":output.exists(),"origin_verified":False,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_stage_inode_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
