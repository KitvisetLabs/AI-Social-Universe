import json,hashlib,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_unicode_frame_offset_scope_fixture.json"
def analyze(d,raw):
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==d["source_blob"]
    m=dict(json.loads(raw)["expected"]);assert m["S1"]=="S1" and m["S2"]=="S2"
    out={k:0 for k in d["expected_counts"]};e=d["expected_raw"]
    for c in d["cases"]:
        s=c["raw"];typed=type(c["offset"]) is int and c["offset"]==s.encode().rfind(b"S2")
        out["normalized_match"]+=unicodedata.normalize("NFKC",s)==e;out["raw_match"]+=s==e;out["typed_actual_offset"]+=typed
        out["strict_frame"]+=s==e and typed and c["offset"]==d["expected_offset"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes();r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
