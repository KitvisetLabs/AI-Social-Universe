import json,hashlib,copy
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_edge_witness_independent_blob_binding_fixture.json"
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
def analyze(d,raw):
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==d["source_git_blob"]
    expected=json.loads(raw)["expected_edges"];pin=digest(expected);out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        a=copy.deepcopy(expected);t=c["transform"]
        if t=="ref":a[0]["ref"]="M-X"
        elif t=="middle":a[0]["next"]=a[1]["prev"]="w9"
        elif t=="reverse":a.reverse()
        elif t=="skip":a=[dict(from_version=1,to_version=3,prev="w1",next="w3",ref="M-skip")]
        elif t=="extra":a[0]["compatible"]=True
        elif t!="none":raise ValueError(t)
        actual=digest(a);claim=actual if c["claim"]=="self" else pin
        linked=len(a)==2 and a[0]["to"]==a[1]["from"] and a[0]["next"]==a[1]["prev"]
        out["self_digest_match"]+=actual==claim;out["linked_adjacency"]+=linked
        out["declared_independent_match"]+=claim==pin;out["actual_independent_match"]+=actual==pin
        out["strict_combined"]+=linked and actual==claim==pin
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes()
    r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
