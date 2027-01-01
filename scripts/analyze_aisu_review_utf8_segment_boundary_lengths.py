import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_utf8_segment_boundary_lengths_fixture.json"
def analyze(d,raw):
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==d["source_blob"]
    e=json.loads(raw)["expected_raw"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        s=c["raw"];b=s.encode();rs=c["ranges"];coverage=[0]*len(b);valid=True
        for lo,hi in rs:
            assert 0<=lo<hi<=len(b)
            for i in range(lo,hi):coverage[i]+=1
            try:b[lo:hi].decode("utf-8")
            except UnicodeDecodeError:valid=False
        complete=all(x==1 for x in coverage);exact=s==e;range_match=rs==d["expected_ranges"]
        out["all_segments_utf8"]+=valid;out["disjoint_complete"]+=complete;out["raw_match"]+=exact;out["exact_ranges"]+=range_match
        out["strict_frame"]+=valid and complete and exact and range_match
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes();r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
