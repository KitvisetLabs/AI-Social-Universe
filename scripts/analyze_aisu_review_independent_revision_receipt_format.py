"""Synthetic revision receipt format/version comparator."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def encode(row): return json.dumps(row,sort_keys=True,separators=(",",":"))
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_revision_receipt_format_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    receipts=[dict(receipt_id=rid,row_id=row["row_id"],source=row["source"],revision=rev,header_digest=digest(raw)) for rid,row,rev,raw in zip(old["receipt_ids"],old["declaration_context"],old["source_revisions"],old["raw_headers"])]
    expected=[dict(row,**fmt) for row,fmt in zip(receipts,f["formats"])]
    independent=[digest(encode(row)) for row in expected]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="version-float": observed[0]["format_version"]=1.0
        if case=="format-alias": observed[0]["format"]="RECEIPT-FORMAT-A"
        if case=="format-swapped": observed[0]["format"],observed[1]["format"]=observed[1]["format"],observed[0]["format"]
        if case=="version-swapped": observed[0]["format_version"],observed[1]["format_version"]=observed[1]["format_version"],observed[0]["format_version"]
        if case=="unknown-key": observed[0]["alias"]="receipt-format-A"
        if case=="missing-format": del observed[0]["format"]
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"receipt_id","row_id","source","revision","header_digest","format","format_version"} and type(d["format_version"]) is int and all(type(v) is str for k,v in d.items() if k!="format_version") for d in observed)
        context_exact=typed and observed==expected
        raw=list(map(encode,observed))
        if case=="self-rehash": raw[0]+=" "; pins[0]=digest(raw[0])
        if case=="lexical-whitespace": raw[0]+=" "
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
