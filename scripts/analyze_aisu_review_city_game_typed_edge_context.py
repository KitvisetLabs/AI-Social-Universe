"""Synthetic typed edge context on independently pinned graph evidence."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_typed_edge_context_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    digest=lambda x:hashlib.sha256(encode(x)).hexdigest()
    assert digest(ref["graph"])==ref["digest"]
    e=ref["graph"]["edges"][0]; nodes={v["id"]:v["evidence"] for v in ref["graph"]["nodes"]}
    ctx={"schema":"synthetic-edge-context-v1","graph_digest":ref["digest"],"ordinal":0,"relation_type":"directed-source-receipt","from":{"id":e["from"],"evidence_digest":digest(nodes[e["from"]])},"to":{"id":e["to"],"evidence_digest":digest(nodes[e["to"]])},"witness":e["witness"]}
    expected=dict(context=ctx,context_digest=digest(ctx))
    decisions={}
    for c in f["cases"]:
        decisions[c["id"]]="synthetic-match" if encode(c["receipt"])==encode(expected) else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
