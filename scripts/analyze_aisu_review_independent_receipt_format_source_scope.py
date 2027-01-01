"""Synthetic revision receipt format source scope comparator."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def encode(row): return json.dumps(row,sort_keys=True,separators=(",",":"))
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_receipt_format_source_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    receipts=[dict(receipt_id=rid,row_id=row["row_id"],source=row["source"],revision=rev,header_digest=digest(raw),**fmt) for rid,row,rev,raw,fmt in zip(old["receipt_ids"],old["declaration_context"],old["source_revisions"],old["raw_headers"],old["formats"])]
    expected=[dict(row,**scope) for row,scope in zip(receipts,f["format_sources"])]
    independent=[digest(encode(row)) for row in expected]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="namespace-alias": observed[0]["source_namespace"]="FIXTURE-A"
        if case=="path-swapped": observed[0]["source_path"],observed[1]["source_path"]=observed[1]["source_path"],observed[0]["source_path"]
        if case=="revision-swapped": observed[0]["source_revision"],observed[1]["source_revision"]=observed[1]["source_revision"],observed[0]["source_revision"]
        if case=="revision-bool": observed[0]["source_revision"]=True
        if case=="missing-key": del observed[0]["source_path"]
        if case=="unknown-key": observed[0]["alias"]="format/A.json"
        if case=="source-self-rehash": observed[0]["source_namespace"]="FIXTURE-A"
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)==set(expected[0]) and type(d["format_version"]) is int and all(type(v) is str for k,v in d.items() if k!="format_version") for d in observed)
        context_exact=typed and observed==expected
        raw=list(map(encode,observed))
        if case=="source-self-rehash": pins[0]=digest(raw[0])
        if case=="raw-whitespace": raw[0]+=" "
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
