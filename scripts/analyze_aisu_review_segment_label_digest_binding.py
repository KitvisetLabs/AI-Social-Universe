import json,hashlib,copy
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_segment_label_digest_binding_fixture.json"
def blob(x):return hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()
def digest(x):return hashlib.sha256(x).hexdigest()
def analyze(d,pins_raw,raw):
    assert blob(pins_raw)==d["pins_blob"]
    p=json.loads(pins_raw);a,b=p["observations"];k=a["byte_length"];n=b["byte_length"];new=raw[:n]
    assert blob(new[:k])==a["blob"] and blob(new)==b["blob"]
    expected=[["old",0,k],["append",k,n]];pin={label:digest(new[lo:hi]) for label,lo,hi in expected}
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=copy.deepcopy(expected);candidate=new;t=c["transform"]
        if t=="swap":rows[0][0],rows[1][0]=rows[1][0],rows[0][0]
        elif t=="reverse":rows.reverse()
        elif t=="shift":rows[0][2]-=1;rows[1][1]-=1
        elif t=="mutate":candidate=bytes([new[0]^1])+new[1:]
        elif t=="duplicate":rows.append(rows[-1][:])
        actual=[digest(candidate[lo:hi]) for label,lo,hi in rows];claims=actual[:]
        if t=="claim":claims[0]="0"*64
        dset=set(actual)==set(pin.values());lmap={r[0]:v for r,v in zip(rows,actual)}==pin
        selfmatch=claims==actual;ordered=rows==expected
        out["content_digest_set"]+=dset;out["actual_label_digest_map"]+=lmap;out["self_claim_match"]+=selfmatch
        out["ordered_label_ranges"]+=ordered;out["strict_segments"]+=dset and lmap and selfmatch and ordered
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
    r=analyze(d,pins,raw);assert r==d["expected_counts"],r
    print(r)
