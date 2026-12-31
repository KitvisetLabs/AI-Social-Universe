import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_digest_document_context_fixture.json"
def blob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
def analyze(d,raw):
    e=d["expected"]
    assert blob(raw)==e["git_blob"]
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        candidate=raw if c["transform"]=="none" else raw+b"\n"
        flags={"digest":blob(candidate)==e["git_blob"],**{k:c[k]==e[k] for k in ("document","revision","purpose")}}
        for k,v in flags.items():out[k]+=v
        out["all"]+=all(flags.values())
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes()
    r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
