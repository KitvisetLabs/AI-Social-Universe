import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_same_path_distinct_blob_scope_fixture.json"
def blob(raw):return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
def analyze(d,raw):
    a,b=d["observations"];old=raw[:a["byte_length"]];new=raw[:b["byte_length"]]
    delta=d["append_delta"].encode()
    return dict(prefix_match=new==old+delta,blob_distinct=blob(old)!=blob(new),delta_bytes=len(new)-len(old),old_blob_exact=blob(old)==a["blob"],new_blob_exact=blob(new)==b["blob"],actual_authority=None)
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["path"]).read_bytes()
    r=analyze(d,raw);assert r==d["expected"],r
    print(r)
