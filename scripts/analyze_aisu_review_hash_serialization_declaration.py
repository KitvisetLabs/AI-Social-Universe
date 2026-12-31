import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_hash_serialization_declaration_fixture.json"
def blob(x):return hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()
def encode(v,mode):
    if mode=="pretty-sorted-utf8":return json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False).encode()
    return json.dumps(v,sort_keys=mode=="compact-sorted-utf8",separators=(",",":"),ensure_ascii=False).encode()
def analyze(d,pins,raw):
    assert blob(pins)==d["pins_blob"]
    p=json.loads(pins);a,b=p["observations"];old=raw[:a["byte_length"]];new=raw[:b["byte_length"]]
    assert blob(old)==a["blob"] and blob(new)==b["blob"]
    v=[{"label":"old","offset":0,"length":len(old),"digest":hashlib.sha256(old).hexdigest()},{"label":"append","offset":len(old),"length":len(new)-len(old),"digest":hashlib.sha256(new[len(old):]).hexdigest()}]
    e=d["expected_policy"];pin=hashlib.sha256(encode(v,e["serialization"])).hexdigest();out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        actual=hashlib.new(c["algorithm"].lower(),encode(v,c["serialization"])).hexdigest();claim=actual if c["claim"]=="self" else pin
        a=c["algorithm"]==e["algorithm"];s=c["serialization"]==e["serialization"]
        out["self_claim"]+=claim==actual;out["algorithm_exact"]+=a;out["serialization_exact"]+=s;out["independent_digest"]+=actual==pin;out["strict"]+=a and s and claim==actual==pin
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
    r=analyze(d,pins,raw);assert r==d["expected_counts"],r
    print(r)
