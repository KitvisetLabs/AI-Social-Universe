import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_same_blob_revision_scope_fixture.json"
def analyze(d,raw):
    e=d["expected"];got=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    assert got==e["blob"]
    observed={(o["revision"],o["blob"]) for o in d["observations"]};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        m={k:v for k,v in c.items() if k!="id"}
        out["claimed_blob"]+=m["blob"]==e["blob"]
        out["observed_tuple"]+=m["repo"]==e["repo"] and m["path"]==e["path"] and (m["revision"],m["blob"]) in observed
        out["expected_revision"]+=m["revision"]==e["revision"]
        out["strict_envelope"]+=m==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected"]["path"]).read_bytes()
    r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
