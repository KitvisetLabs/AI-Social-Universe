"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_diagnostic_independent_peer_recheck import evaluate as peer_recheck
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"p";q=Path(d)/"q"
        p.write_text(r["source"],encoding="utf-8")
        if r["peer"] is not None:q.write_text(r["peer"],encoding="utf-8")
        if not q.exists():return peer_recheck({"change":"none","independent":False,"permit":r["permit"]})
        with p.open("r",encoding="utf-8") as f,q.open("r",encoding="utf-8") as g:
            initial=(f.read(),g.read())
            if r["mutate"]:q.write_text("changed",encoding="utf-8")
            f.seek(0);g.seek(0)
            final=(f.read(),g.read())
            ok=not p.samefile(q) and initial==final==("source","witness")
        return peer_recheck({"change":"none","independent":ok,"permit":r["permit"]})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_peer_role_content_binding_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
