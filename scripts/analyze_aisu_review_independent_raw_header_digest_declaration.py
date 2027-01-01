"""Synthetic source context and digest independently declared."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_raw_header_digest_declaration_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    independent=list(map(digest,json.loads(prior)["raw_headers"]))
    context=f["declaration_context"]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        raw=list(f["raw_headers"])
        declarations=[dict(row,digest=pin) for row,pin in zip(context,independent)]
        body=b"fictional document"
        observed_body=body
        if case=="algorithm-alias": declarations[0]["algorithm"]="SHA256"
        if case=="source-alias": declarations[0]["source"]="DOCUMENT-A"
        if case=="digest-swapped": declarations[0]["digest"],declarations[1]["digest"]=declarations[1]["digest"],declarations[0]["digest"]
        if case=="row-id-swapped": declarations[0]["row_id"],declarations[1]["row_id"]=declarations[1]["row_id"],declarations[0]["row_id"]
        if case=="version-bool": declarations[0]["version"]=True
        if case=="missing-field": del declarations[0]["source"]
        if case=="extra-field": declarations[0]["alias"]="document-A"
        if case=="whitespace-rehash": raw[0]=raw[0].replace(":",": ",1); declarations[0]["digest"]=digest(raw[0])
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"row_id","source","algorithm","version","digest"} and all(type(d[key]) is str for key in ("row_id","source","algorithm","digest")) and type(d["version"]) is int for d in declarations)
        context_exact=typed and [{k:v for k,v in d.items() if k!="digest"} for d in declarations]==context
        pin_exact=typed and [d["digest"] for d in declarations]==independent
        matches=typed and [d["digest"] for d in declarations]==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
