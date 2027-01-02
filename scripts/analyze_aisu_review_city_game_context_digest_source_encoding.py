"""Synthetic independent context source bytes and encoding declaration."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError("duplicate")
        out[k]=v
    return out
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_context_digest_source_encoding_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    frame=bytes.fromhex(ref["payload_hex"]); field=ref["fields"][5]; segment=frame[field["payload_offset"]:field["end"]]
    assert field["label"]=="context" and hashlib.sha256(frame).hexdigest()==ref["digest"] and hashlib.sha256(segment).hexdigest()==ref["context_digest"]
    expected=dict(encoding="utf8-json-canonical-v1",source_field="context",source_blob="83aca0f5af4c3ae8f5f48b3a9db21f6df0a7652b",source_revision="R321",source_frame_digest=ref["digest"],byte_length=len(segment),byte_digest=ref["context_digest"],raw=segment.decode("utf-8"))
    assert f["prior_blob"]==expected["source_blob"]
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        try:
            decoded=json.loads(x["raw"],object_pairs_hook=unique)
            match=type(x["byte_length"]) is int and x==expected and encode(decoded)==x["raw"] and type(decoded["ordinal"]) is int
        except (ValueError,TypeError,KeyError): match=False
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,context_bytes=len(segment),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
