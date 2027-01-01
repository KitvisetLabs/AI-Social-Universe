import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_append_boundary_offset_scope_fixture.json"
def blob(x):return hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()
def analyze(d,pins_raw,raw):
    assert blob(pins_raw)==d["pins_blob"]
    p=json.loads(pins_raw);a,b=p["observations"];old=raw[:a["byte_length"]];new=raw[:b["byte_length"]]
    assert blob(old)==a["blob"] and blob(new)==b["blob"]
    e=d["expected_boundary"];assert e=={"offset":len(old),"length":len(new)-len(old)}
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        f=c["boundary"];end=int(f["offset"])+int(f["length"])
        vals=all(type(f[k]) is int and f[k]==e[k] for k in e)
        candidate=bytes([new[0]^1])+new[1:] if c["mutate"] else new
        match=blob(candidate)==b["blob"]
        out["coerced_end_match"]+=end==len(new);out["typed_values_match"]+=vals
        out["full_blob_match"]+=match;out["strict_boundary"]+=vals and f==e and match
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
    r=analyze(d,pins,raw);assert r==d["expected_counts"],r
    print(r)
