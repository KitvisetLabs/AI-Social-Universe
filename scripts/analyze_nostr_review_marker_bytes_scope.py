"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_exact_tuple_source_recheck import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["scope"]!=["sequential","reviewer","offline"] or r["current"] is not True:
        return hold
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/"marker"
        markers=[]
        for v in (r["first"],r["last"]):
            if type(v) is not str:
                return hold
            p.write_bytes(v.encode("utf-8"))
            markers.append(p.read_bytes())
        if markers!=[b"w2",b"w2"]:
            return hold
    return prior({"initial":r["scope"],"final":r["scope"],"source_initial":"w2","source_final":"w2","current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_review_marker_bytes_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
