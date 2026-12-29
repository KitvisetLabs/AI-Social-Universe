"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_diagnostic_source_alias_boundary import evaluate as alias_scope
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"local";q=Path(d)/"peer"
        p.write_text(r["local"],encoding="utf-8")
        if r["peer"] is not None:q.write_text(r["peer"],encoding="utf-8")
        match=q.exists() and not p.samefile(q) and p.read_text(encoding="utf-8")==q.read_text(encoding="utf-8")=="current"
        return alias_scope({"kind":"distinct","recipient":r["recipient"],"current":match and r["fresh"] is True})

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_diagnostic_source_content_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
