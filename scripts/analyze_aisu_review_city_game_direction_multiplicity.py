"""Synthetic direction and graph multiplicity on an independent source relation."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_direction_multiplicity_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    assert hashlib.sha256(encode(ref["relation"])).hexdigest()==ref["witness"]
    graph=dict(schema="synthetic-receipt-graph-v1",nodes=[dict(id="predecessor",evidence=ref["relation"]["predecessor"]),dict(id="subject",evidence=ref["relation"]["subject"])],edges=[{"from":"predecessor","to":"subject","kind":"source-receipt","witness":ref["witness"]}])
    expected=dict(graph=graph,digest=hashlib.sha256(encode(graph)).hexdigest())
    decisions={}
    for c in f["cases"]:
        decisions[c["id"]]="synthetic-match" if encode(c["receipt"])==encode(expected) else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,nodes=len(graph["nodes"]),edges=len(graph["edges"]),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
