import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_namespace_version_doc_pin_fixture.json"
def analyze(d,raw):
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==d["source_git_blob"]
    expected=json.loads(raw)["expected"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        rows=expected[::-1] if c["change"]=="reverse" else expected
        projection=dict(rows)==dict(expected);version=type(c.get("version")) is int and c["version"]==d["expected_version"]
        order=rows==expected
        out["mapping_projection"]+=projection;out["version_exact_int"]+=version;out["exact_ordered_rows"]+=order
        out["strict"]+=projection and version and order and c["change"]!="extra"
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes();r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
