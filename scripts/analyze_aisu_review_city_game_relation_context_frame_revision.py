"""Synthetic independent typed edge context frame and source revision."""
import json,hashlib,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_relation_context_frame_revision_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    context=json.dumps(ref["context"],sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    assert hashlib.sha256(context).hexdigest()==ref["context_digest"]
    source_path="research/architecture/aisu_review_city_game_typed_edge_context_fixture.json"; source_blob="3df1ac49590e8b6c5eb326a1f89b1403f7aa5410"
    assert f["prior_path"]==source_path and f["prior_blob"]==source_blob
    parts=[x.encode("utf-8") for x in ("R319","KitvisetLabs/AI-Social-Universe","e2c9b17f31f8b1eca510e4c79f36c6ab9ebc8e1e",source_path,source_blob)]+[context,ref["context_digest"].encode("utf-8")]
    payload=b"SYNTHETIC-EDGE-CONTEXT-V1\0"+b"".join(struct.pack(">I",len(x))+x for x in parts)
    expected=dict(scheme="be32-utf8-v1",byte_length=len(payload),payload_hex=payload.hex(),digest=hashlib.sha256(payload).hexdigest())
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        decisions[c["id"]]="synthetic-match" if type(x["byte_length"]) is int and x==expected else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,frame_fields=len(parts),frame_bytes=len(payload),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
