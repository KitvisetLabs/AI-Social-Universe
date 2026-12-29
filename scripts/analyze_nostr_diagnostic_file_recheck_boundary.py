"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import os
from tempfile import TemporaryDirectory
from analyze_nostr_diagnostic_source_content_boundary import evaluate as content_scope
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"f"; p.write_bytes(b"current")
        with p.open("rb") as fd:
            before=os.fstat(fd.fileno())
            initial=fd.read()
            if r["change"]=="replace":
                q=Path(d)/"q";q.write_bytes(b"current");os.replace(q,p)
            elif r["change"]=="mutate":p.write_bytes(b"changed")
            elif r["change"]=="truncate":p.write_bytes(b"")
            fd.seek(0); after=os.fstat(fd.fileno()); current=fd.read()
            identity=(before.st_dev,before.st_ino)==(p.stat().st_dev,p.stat().st_ino)
            ok=identity and before.st_size==after.st_size and initial==current==b"current"
        return content_scope({"local":"current" if ok else "old","peer":"current","recipient":r["recipient"],"fresh":ok})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_file_recheck_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
