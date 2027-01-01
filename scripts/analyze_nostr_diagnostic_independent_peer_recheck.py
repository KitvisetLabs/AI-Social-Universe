"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import os
from tempfile import TemporaryDirectory
from analyze_nostr_diagnostic_final_scope_recheck import evaluate as final_scope
def identity(s):return (s.st_dev,s.st_ino)
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"p";q=Path(d)/"q";p.write_bytes(b"current");q.write_bytes(b"current")
        with p.open("rb") as f,q.open("rb") as g:
            initial=(identity(os.fstat(f.fileno())),identity(os.fstat(g.fileno())))
            captured=(f.read(),g.read())
            if r["change"]=="alias":q.unlink();q.hardlink_to(p)
            elif r["change"]=="replace":
                t=Path(d)/"t";t.write_bytes(b"current");os.replace(t,q)
            matched=initial==(identity(p.stat()),identity(q.stat())) and not p.samefile(q) and captured==(b"current",b"current")
        ok=matched and r["independent"] is True and r["permit"] is True
        return final_scope({"change":"none","first_p":"review","final_p":"review","first_r":"r1","final_r":"r1","permit":ok})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_independent_peer_recheck_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
