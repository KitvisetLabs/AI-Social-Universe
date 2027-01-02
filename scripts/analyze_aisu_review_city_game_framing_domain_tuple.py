"""Synthetic independent binary domain framing and tuple lengths."""
import json,hashlib,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_framing_domain_tuple_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    p=next(c["receipt"]["frame"] for c in old["cases"] if c["id"]=="exact")
    source=p["source"]
    parts=[source[k].encode("utf-8") for k in ("repository","commit","path","blob")]+[p["group_witness"].encode("utf-8")]
    payload=b"SYNTHETIC-GROUP-SOURCE-V1\0"+b"".join(struct.pack(">I",len(x))+x for x in parts)
    expected=dict(scheme="be32-utf8-v1",byte_length=len(payload),payload_hex=payload.hex(),digest=hashlib.sha256(payload).hexdigest())
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]; match=type(x["byte_length"]) is int and x==expected
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,frame_bytes=len(payload),field_count=len(parts),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
