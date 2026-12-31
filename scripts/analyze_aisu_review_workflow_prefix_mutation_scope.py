import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_workflow_prefix_mutation_scope_fixture.json"
def blob(x):return hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()
def analyze(d,pins_raw,raw):
    assert blob(pins_raw)==d["pins_blob"]
    p=json.loads(pins_raw);a,b=p["observations"];old=raw[:a["byte_length"]];new=raw[:b["byte_length"]];delta=new[len(old):]
    assert blob(old)==a["blob"] and blob(new)==b["blob"] and delta==p["append_delta"].encode()
    flip=lambda x:bytes([x[0]^1])+x[1:]
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        t=c["transform"];z=new
        if t=="old":z=flip(old)+delta
        elif t=="append":z=old+flip(delta)
        elif t=="truncate":z=new[:-1]
        elif t=="trailing":z=new+b"\n"
        elif t=="both":z=flip(old)+flip(delta)
        elif t=="old-only":z=old
        elif t!="none":raise ValueError(t)
        pre=z[:len(old)]==old;ap=z[len(old):]==delta;length=len(z)==len(new);full=blob(z)==b["blob"]
        out["old_prefix_exact"]+=pre;out["append_segment_exact"]+=ap;out["full_length_exact"]+=length;out["full_blob_exact"]+=full;out["strict"]+=pre and ap and length and full
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));root=Path(__file__).resolve().parents[1];pins=(root/d["pins_path"]).read_bytes();raw=(root/json.loads(pins)["path"]).read_bytes()
    r=analyze(d,pins,raw);assert r==d["expected_counts"],r
    print(r)
