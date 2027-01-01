"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_receiver_record_terminal_clock_binding import evaluate as prior
RECORD='{"receiver_epoch":"r2","context":{"purpose":"sequential","recipient":"reviewer","endpoint":"offline"}}'
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    texts=[]
    with TemporaryDirectory() as d:
        p=Path(d)/"record"
        for encoding in (r["first_encoding"],r["last_encoding"]):
            p.write_bytes(RECORD.encode(encoding))
            try:
                value=p.read_bytes().decode("utf-8","strict")
            except UnicodeError:
                return hold
            if value!=RECORD:
                return hold
            texts.append(value)
    return prior({"caller":14,"initial_tick":14,"terminal_tick":14,"first":texts[0],"last":texts[1],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_record_encoding_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
