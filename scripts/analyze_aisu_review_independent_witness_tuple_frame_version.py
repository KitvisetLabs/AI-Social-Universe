"""Synthetic independent witness tuple frame/version."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_witness_tuple_frame_version_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    original=[encode([label,d,t]) for label,d,t in zip(old["receipt_labels"],old["encoding_declarations"],tuples)]
    metadata=[dict(policy,length=len(b),source=src) for policy,b,src in zip(old["length_policies"],original,old["length_receipt_sources"])]
    witnesses=[[channel,src if channel=="metadata" else row["source_path"],row["source_revision"],digest(encode([decl,meta]) if channel=="metadata" else b)] for channel in old["witness_channels"] for src,row,decl,meta,b in zip(old["length_receipt_sources"],old["format_sources"],old["metadata_encoding"],metadata,original)]
    expected=f["frame_policies"]
    independent=[digest(encode([d,w])) for d,w in zip(expected,witnesses)]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="version-float": observed[0]["version"]=1.0
        if case=="frame-alias": observed[0]["frame"]="METADATA-TUPLE"
        if case=="frame-swapped": observed[0]["frame"],observed[2]["frame"]=observed[2]["frame"],observed[0]["frame"]
        if case=="version-swapped": observed[0]["version"],observed[1]["version"]=observed[1]["version"],observed[0]["version"]
        if case=="missing-frame": del observed[0]["frame"]
        if case=="extra-key": observed[0]["alias"]="metadata"
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"frame","version"} and type(d["frame"]) is str and type(d["version"]) is int for d in observed)
        exact=typed and observed==expected
        raw=[encode([d,w]) for d,w in zip(observed,witnesses)]
        if case=="append-self-rehash": raw[0]+=b" "; pins[0]=digest(raw[0])
        if case=="raw-append": raw[0]+=b" "
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=exact,pin_exact=pin_exact,witness_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
