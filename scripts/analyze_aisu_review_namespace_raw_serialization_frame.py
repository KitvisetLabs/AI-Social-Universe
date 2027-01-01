import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_namespace_raw_serialization_frame_fixture.json"
def analyze(d,raw):
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==d["source_git_blob"]
    e=json.loads(raw)["expected"];enc=lambda x:json.dumps(x,separators=(",",":"),ensure_ascii=False).encode();pin=enc(e);out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        t=c["transform"];x=pin
        if t=="pretty":x=json.dumps(e,indent=2).encode()
        elif t=="escape":x=pin.replace(b"S1",b"\\u00531",1)
        elif t=="space":x=b" "+pin
        elif t=="reverse":x=enc(e[::-1])
        declared=len(x) if c["length"]=="actual" else len(x)-1
        parsed=json.loads(x)==e;exact=x==pin;length=declared==len(x)
        out["parsed_match"]+=parsed;out["raw_match"]+=exact;out["length_match"]+=length;out["strict_frame"]+=exact and length
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes();r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
