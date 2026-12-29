"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from analyze_nostr_receiver_record_terminal_clock_binding import evaluate as prior
EXPECTED=sha256(b'{"receiver_epoch":"r2","context":{"purpose":"sequential","recipient":"reviewer","endpoint":"offline"}}').digest()
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True or any(type(t) is not int or t!=14 for t in (r["initial_tick"],r["terminal_tick"])):
        return hold
    with TemporaryDirectory() as d:
        p=Path(d)/"record"
        for raw in (r["first"],r["last"]):
            p.write_bytes(raw.encode("utf-8"))
            if sha256(p.read_bytes()).digest()!=EXPECTED:
                return hold
    return prior({"caller":14,"initial_tick":14,"terminal_tick":14,"first":r["first"],"last":r["last"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_byte_pin_terminal_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
