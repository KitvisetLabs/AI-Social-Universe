"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_scope_before_clock_observations import evaluate as prior
def unique(pairs):
    result={}
    for name,value in pairs:
        if name in result:
            raise ValueError("duplicate")
        result[name]=value
    return result
def parse(raw):
    try:
        obj=json.loads(raw,object_pairs_hook=unique)
    except (TypeError,ValueError):
        return None
    expected={"purpose":"sequential","recipient":"reviewer","endpoint":"offline"}
    if type(obj) is dict and obj==expected:
        return [obj["purpose"],obj["recipient"],obj["endpoint"]]
    return None
def evaluate(r):
    if r["current"] is not True:
        return {"public":{"status":"hold","authority":False},"private_test_reads":0}
    a,b=parse(r["initial"]),parse(r["final"])
    if a is None or b is None:
        return {"public":{"status":"hold","authority":False},"private_test_reads":0}
    return prior({"initial":a,"final":b,"current":True})
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_strict_review_context_bytes_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
