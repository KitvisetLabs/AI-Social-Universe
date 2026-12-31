import json,hashlib,posixpath
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_source_repository_manifest_scope_fixture.json"
def analyze(d,raw):
    e=d["expected_manifest"];actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest();out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        m=c["manifest"]
        loose=(m["repo"].casefold()==e["repo"].casefold() and posixpath.normpath(m["path"]).casefold()==e["path"].casefold() and e["revision"].startswith(m["revision"].lower()) and m["git_blob"]==e["git_blob"])
        out["loose_alias_match"]+=loose
        out["repo_exact"]+=m["repo"]==e["repo"];out["path_exact"]+=m["path"]==e["path"]
        out["revision_exact"]+=m["revision"]==e["revision"];out["blob_claim_exact"]+=m["git_blob"]==e["git_blob"]
        out["source_blob_match"]+=actual==e["git_blob"];out["strict_tuple"]+=m==e and actual==e["git_blob"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["expected_manifest"]["path"]).read_bytes()
    r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
