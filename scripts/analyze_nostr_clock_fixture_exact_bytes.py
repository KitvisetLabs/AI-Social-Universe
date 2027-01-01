"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_marker_independent_tick_scope import evaluate as prior
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if type(r["caller"]) is not int or r["current"] is not True:
        return hold
    with TemporaryDirectory() as d:
        p=Path(d)/"tick"
        observed=[]
        for marker in (r["first"],r["last"]):
            if type(marker) is not str:
                return hold
            p.write_bytes(marker.encode("utf-8"))
            observed.append(p.read_bytes())
        target=str(r["caller"]).encode("ascii")
        if observed!=[target,target]:
            return hold
    return prior({"caller":r["caller"],"terminal":r["caller"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_clock_fixture_exact_bytes_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
