"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_receiver_byte_pin_terminal_scope import evaluate as prior
RECORD='{"receiver_epoch":"r2","context":{"purpose":"sequential","recipient":"reviewer","endpoint":"offline"}}'
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    ticks=[r[k] for k in ("caller","initial","terminal","floor")]
    if any(type(v) is not int for v in ticks):
        return hold
    with TemporaryDirectory() as d:
        observed=[]
        for i,v in enumerate(ticks):
            p=Path(d)/str(i)
            p.write_bytes(str(v).encode("ascii"))
            observed.append(p.read_bytes())
        if observed!=[b"14"]*4:
            return hold
    return prior({"first":RECORD,"last":RECORD,"initial_tick":14,"terminal_tick":14,"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_independent_epoch_floor_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
