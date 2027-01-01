"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_diagnostic_recipient_endpoint_scope import evaluate as recipient_scope
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"a"; q=Path(d)/"b"
        p.write_text("invented",encoding="utf-8")
        if r["kind"]=="distinct": q.write_text("invented",encoding="utf-8")
        elif r["kind"]=="alias": q.hardlink_to(p)
        distinct=q.exists() and not p.samefile(q)
        return recipient_scope({"grant_endpoint":"local","request_endpoint":"local","grant_recipient":"r1","request_recipient":"r1" if r["recipient"] is True else "r2","current":r["current"] if distinct else False})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_source_alias_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
