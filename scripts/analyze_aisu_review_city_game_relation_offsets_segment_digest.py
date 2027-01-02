"""Synthetic independently parsed relation frame offsets and context digest."""
import json,hashlib,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DOMAIN=b"SYNTHETIC-EDGE-CONTEXT-V1\0"
LABELS=("revision","repository","commit","path","blob","context","context_digest")
def parse(raw):
    if not raw.startswith(DOMAIN): raise ValueError("domain")
    off=len(DOMAIN); fields=[]; vals=[]
    for label in LABELS:
        if off+4>len(raw): raise ValueError("prefix")
        length=struct.unpack_from(">I",raw,off)[0]; start=off+4; end=start+length
        if end>len(raw): raise ValueError("length")
        field=raw[start:end]; field.decode("utf-8"); vals.append(field)
        fields.append(dict(label=label,prefix_offset=off,payload_offset=start,length=length,end=end,segment_digest=hashlib.sha256(field).hexdigest()))
        off=end
    if off!=len(raw) or fields[5]["segment_digest"]!=vals[6].decode("utf-8"): raise ValueError("trailing/digest")
    return fields
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_relation_offsets_segment_digest_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    payload=bytes.fromhex(ref["payload_hex"]); fields=parse(payload); ctx=fields[5]
    assert len(payload)==ref["byte_length"] and hashlib.sha256(payload).hexdigest()==ref["digest"]
    expected=dict(ref,fields=fields,context_digest=ctx["segment_digest"])
    enc=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        try: match=enc(x)==enc(expected) and parse(bytes.fromhex(x["payload_hex"]))==fields
        except (ValueError,UnicodeError,KeyError,TypeError): match=False
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,frame_bytes=len(payload),context_offset=ctx["payload_offset"],context_length=ctx["length"],context_digest=ctx["segment_digest"],decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
