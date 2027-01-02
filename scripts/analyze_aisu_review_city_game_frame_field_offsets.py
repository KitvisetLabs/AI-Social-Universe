"""Synthetic independently parsed field offsets and exact frame consumption."""
import json,hashlib,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DOMAIN=b"SYNTHETIC-GROUP-SOURCE-V1\0"
LABELS=("repository","commit","path","blob","group_witness")
def parse(raw):
    if not raw.startswith(DOMAIN): raise ValueError("domain")
    off=len(DOMAIN); rows=[]
    for label in LABELS:
        if off+4>len(raw): raise ValueError("prefix")
        length=struct.unpack_from(">I",raw,off)[0]
        start=off+4; end=start+length
        if end>len(raw): raise ValueError("span")
        raw[start:end].decode("utf-8")
        rows.append(dict(label=label,prefix_offset=off,payload_offset=start,length=length,end=end))
        off=end
    if off!=len(raw): raise ValueError("trailing")
    return rows
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_frame_field_offsets_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    b=bytes.fromhex(ref["payload_hex"]); offsets=parse(b)
    assert len(b)==ref["byte_length"] and hashlib.sha256(b).hexdigest()==ref["digest"]
    expected=dict(ref,offsets=offsets)
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        try:
            raw=bytes.fromhex(x["payload_hex"]); parsed=parse(raw)
            match=type(x["byte_length"]) is int and all(type(v) is int for z in x["offsets"] for k,v in z.items() if k!="label") and x==expected and parsed==offsets and hashlib.sha256(raw).hexdigest()==ref["digest"]
        except (ValueError,UnicodeError,KeyError,TypeError): match=False
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,frame_bytes=len(b),offsets=offsets,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
