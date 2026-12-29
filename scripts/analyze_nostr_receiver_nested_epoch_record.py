"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_strict_review_context_bytes import unique,parse
from analyze_nostr_context_receiver_epoch_binding import evaluate as prior
def decode(raw):
    try:
        obj=json.loads(raw,object_pairs_hook=unique)
        if type(obj) is not dict or set(obj)!={"receiver_epoch","context"}:
            return None
        if obj["receiver_epoch"]!="r2" or parse(json.dumps(obj["context"])) is None:
            return None
        return obj
    except (TypeError,ValueError,UnicodeError):
        return None
def evaluate(r):
    hold={"public":{"status":"hold","authority":False},"private_test_reads":0}
    if r["current"] is not True:
        return hold
    records=[]
    with TemporaryDirectory() as d:
        p=Path(d)/"receiver"
        for raw in (r["first"],r["last"]):
            if type(raw) is not str:
                return hold
            p.write_bytes(raw.encode("utf-8"))
            item=decode(p.read_bytes())
            if item is None:
                return hold
            records.append(item)
    a,b=records
    return prior({"initial":json.dumps(a["context"]),"final":json.dumps(b["context"]),"first_epoch":a["receiver_epoch"],"last_epoch":b["receiver_epoch"],"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_receiver_nested_epoch_record_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
