import json,hashlib,copy
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_segment_envelope_digest_scope_fixture.json"
def blob(x):return hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()
def sha(x):return hashlib.sha256(x).hexdigest()
def envelope(rows,raw):
    return [dict(label=label,offset=lo,length=hi-lo,digest=sha(raw[lo:hi])) for label,lo,hi in rows]
def h(v):return sha(json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode())
def analyze(d,pins_raw,raw):
    assert blob(pins_raw)==d["pins_blob"]
    p=json.loads(pins_raw);a,b=p["observations"];k=a["byte_length"];n=b["byte_length"];new=raw[:n]
    assert blob(new[:k])==a["blob"] and blob(new)==b["blob"]
    rows0=[["old",0,k],["append",k,n]];expected=envelope(rows0,new);pin=h(expected)
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=copy.deepcopy(rows0);candidate=new;t=c["transform"]
        if t=="swap":rows[0][0],rows[1][0]=rows[1][0],rows[0][0]
        elif t=="reverse":rows.reverse()
        elif t=="shift":rows[0][2]-=1;rows[1][1]-=1
        elif t=="mutate":candidate=bytes([new[0]^1])+new[1:]
        v=envelope(rows,candidate)
        if t=="extra":v[0]["verified"]=True
        actual=h(v);claim=actual if c["claim"]=="self" else pin
        out["self_envelope_claim"]+=claim==actual;out["content_digest_set"]+={x["digest"] for x in v}=={x["digest"] for x in expected}
        out["declared_pin_match"]+=claim==pin;out["actual_envelope_pin_match"]+=actual==pin
        out["strict"]+=v==expected and claim==actual==pin
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
    r=analyze(d,pins,raw);assert r==d["expected_counts"],r
    print(r)
