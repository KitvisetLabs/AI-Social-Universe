import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_range_partition_scope_fixture.json"
def blob(x):return hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()
def analyze(d,pins_raw,raw):
    assert blob(pins_raw)==d["pins_blob"]
    p=json.loads(pins_raw);a,b=p["observations"];old=raw[:a["byte_length"]];new=raw[:b["byte_length"]]
    assert blob(old)==a["blob"] and blob(new)==b["blob"]
    e=d["expected_ranges"];assert e==[[0,len(old)],[len(old),len(new)]]
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rs=c["ranges"];counts=[0]*len(new)
        for lo,hi in rs:
            assert 0<=lo<hi<=len(new)
            for i in range(lo,hi):counts[i]+=1
        out["summed_length_match"]+=sum(hi-lo for lo,hi in rs)==len(new)
        out["full_union"]+=all(counts)
        out["disjoint_complete"]+=all(x==1 for x in counts)
        out["exact_ordered_partition"]+=rs==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
    r=analyze(d,pins,raw);assert r==d["expected_counts"],r
    print(r)
