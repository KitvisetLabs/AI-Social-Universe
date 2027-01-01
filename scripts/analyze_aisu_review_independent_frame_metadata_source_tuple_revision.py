"""Synthetic frame metadata source namespace/path/revision witness."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_frame_metadata_source_tuple_revision_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    original=[encode([label,d,t]) for label,d,t in zip(old["receipt_labels"],old["encoding_declarations"],tuples)]
    metadata=[dict(policy,length=len(b),source=src) for policy,b,src in zip(old["length_policies"],original,old["length_receipt_sources"])]
    witnesses=[[channel,src if channel=="metadata" else row["source_path"],row["source_revision"],digest(encode([decl,meta]) if channel=="metadata" else b)] for channel in old["witness_channels"] for src,row,decl,meta,b in zip(old["length_receipt_sources"],old["format_sources"],old["metadata_encoding"],metadata,original)]
    expected_raw=[encode([d,w]) for d,w in zip(old["frame_policies"],witnesses)]
    expected=[dict(d,unit=old["length_unit"],length=len(b),source=src,revision=rev,namespace=ns) for d,b,src,rev,ns in zip(old["frame_policies"],expected_raw,old["frame_length_sources"],old["frame_length_revisions"],f["metadata_namespaces"])]
    meta_independent=[digest(encode(d)) for d in expected]
    payload_independent=list(map(digest,expected_raw))
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        raw=list(expected_raw)
        mp=list(meta_independent)
        pp=list(payload_independent)
        body=b"fictional document"
        observed_body=body
        if case=="path-alias": observed[0]["source"]="./"+observed[0]["source"]
        if case=="revision-swapped": observed[0]["revision"],observed[1]["revision"]=observed[1]["revision"],observed[0]["revision"]
        if case=="namespace-alias": observed[0]["namespace"]="SCOPE-A"
        if case=="namespace-bool": observed[0]["namespace"]=True
        if case=="missing-key": del observed[0]["source"]
        if case=="extra-key": observed[0]["alias"]="scope-A"
        if case=="metadata-self-rehash": observed[0]["namespace"]="SCOPE-A"; mp[0]=digest(encode(observed[0]))
        if case=="payload-self-rehash": raw[0]+=b" "; pp[0]=digest(raw[0])
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"frame","version","unit","length","source","revision","namespace"} and type(d["version"]) is int and type(d["length"]) is int and all(type(v) is str for k,v in d.items() if k not in ("version","length")) for d in observed)
        exact=typed and observed==expected
        meta_pin=typed and mp==meta_independent
        meta_match=typed and mp==[digest(encode(d)) for d in observed]
        payload_pin=typed and pp==payload_independent
        payload_match=typed and pp==list(map(digest,raw))
        body_exact=observed_body==body
        strict=exact and meta_pin and meta_match and payload_pin and payload_match and body_exact
        for key,val in dict(cases=1,typed=typed,metadata_exact=exact,metadata_pin_exact=meta_pin,metadata_matches=meta_match,payload_pin_exact=payload_pin,payload_matches=payload_match,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
