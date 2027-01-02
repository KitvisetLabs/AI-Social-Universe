"""Synthetic independently pinned per-field digest and context."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_field_digest_context_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    frame=bytes.fromhex(ref["payload_hex"])
    digest=lambda b:hashlib.sha256(b).hexdigest()
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    assert digest(frame)==ref["digest"]
    rows=[]
    for z in ref["offsets"]:
        c=dict(z,frame_digest=ref["digest"],segment_digest=digest(frame[z["payload_offset"]:z["end"]]),scope="synthetic-field-v1")
        rows.append(dict(context=c,context_digest=digest(encode(c))))
    expected=dict(frame_digest=ref["digest"],fields=rows)
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        decisions[c["id"]]="synthetic-match" if encode(x)==encode(expected) else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,fields=len(rows),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
