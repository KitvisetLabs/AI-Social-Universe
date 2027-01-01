"""Synthetic revision receipt envelope comparator."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def encode(row): return json.dumps(row,sort_keys=True,separators=(",",":"))
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_revision_receipt_payload_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    expected=[dict(receipt_id=rid,row_id=row["row_id"],source=row["source"],revision=rev,header_digest=digest(raw)) for rid,row,rev,raw in zip(f["receipt_ids"],old["declaration_context"],old["source_revisions"],old["raw_headers"])]
    independent=[digest(encode(row)) for row in expected]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        receipts=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="receipt-id-swapped": receipts[0]["receipt_id"],receipts[1]["receipt_id"]=receipts[1]["receipt_id"],receipts[0]["receipt_id"]
        if case=="revision-alias": receipts[0]["revision"]="DOCUMENT-A@R1"
        if case=="receipt-id-bool": receipts[0]["receipt_id"]=True
        if case=="extra-field": receipts[0]["alias"]="receipt-01"
        if case=="source-revision-swapped": receipts[0]["source"],receipts[1]["source"]=receipts[1]["source"],receipts[0]["source"]; receipts[0]["revision"],receipts[1]["revision"]=receipts[1]["revision"],receipts[0]["revision"]
        if case=="digest-swapped": receipts[0]["header_digest"],receipts[1]["header_digest"]=receipts[1]["header_digest"],receipts[0]["header_digest"]
        if case=="receipt-reordered": receipts.reverse()
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"receipt_id","row_id","source","revision","header_digest"} and all(type(v) is str for v in d.values()) for d in receipts)
        context_exact=typed and [{k:v for k,v in d.items() if k!="header_digest"} for d in receipts]==[{k:v for k,v in d.items() if k!="header_digest"} for d in expected]
        raw=list(map(encode,receipts))
        if case=="whitespace-rehash": raw[0]+=" "; pins[0]=digest(raw[0])
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
