import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_witness_manifest_exact_scope_fixture.json"
def analyze(d,raw):
    e=d["expected_manifest"];actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        m=c["manifest"]
        out["path_match"]+=m.get("path")==e["path"]
        out["revision_match"]+=m.get("revision")==e["revision"]
        out["claimed_blob_match"]+=m.get("git_blob")==e["git_blob"]
        out["actual_source_blob_match"]+=actual==e["git_blob"]
        out["strict_manifest"]+=m==e and actual==e["git_blob"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected_manifest"]["path"]).read_bytes()
    r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
