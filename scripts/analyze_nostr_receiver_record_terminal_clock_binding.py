"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_receiver_nested_epoch_record import evaluate as prior,decode
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    ticks=(r["caller"],r["initial_tick"],r["terminal_tick"])
    if r["current"] is not True or any(type(v) is not int or v!=14 for v in ticks):
        return hold
    if decode(r["first"]) is None or decode(r["last"]) is None:
        return hold
    return prior({"first":r["first"],"last":r["last"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_record_terminal_clock_binding_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
