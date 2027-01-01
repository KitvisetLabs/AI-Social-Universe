"""Synthetic independent source revision and digest declaration."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_raw_header_declaration_revision_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    independent=list(map(digest,old["raw_headers"]))
    context=[dict(row,revision=rev) for row,rev in zip(old["declaration_context"],f["source_revisions"])]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        raw=list(f["raw_headers"])
        declarations=[dict(row,digest=pin) for row,pin in zip(context,independent)]
        body=b"fictional document"
        observed_body=body
        if case=="revision-swapped": declarations[0]["revision"],declarations[1]["revision"]=declarations[1]["revision"],declarations[0]["revision"]
        if case=="revision-bool": declarations[0]["revision"]=True
        if case=="revision-alias": declarations[0]["revision"]="DOCUMENT-A@R1"
        if case=="source-swapped": declarations[0]["source"],declarations[1]["source"]=declarations[1]["source"],declarations[0]["source"]
        if case=="row-id-swapped": declarations[0]["row_id"],declarations[1]["row_id"]=declarations[1]["row_id"],declarations[0]["row_id"]
        if case=="digest-swapped": declarations[0]["digest"],declarations[1]["digest"]=declarations[1]["digest"],declarations[0]["digest"]
        if case=="self-rehash": raw[0]=raw[0].replace(":",": ",1); declarations[0]["digest"]=digest(raw[0])
        if case=="missing-revision": del declarations[0]["revision"]
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"row_id","source","algorithm","version","revision","digest"} and all(type(d[key]) is str for key in ("row_id","source","algorithm","revision","digest")) and type(d["version"]) is int for d in declarations)
        context_exact=typed and [{k:v for k,v in d.items() if k!="digest"} for d in declarations]==context
        pin_exact=typed and [d["digest"] for d in declarations]==independent
        matches=typed and [d["digest"] for d in declarations]==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
