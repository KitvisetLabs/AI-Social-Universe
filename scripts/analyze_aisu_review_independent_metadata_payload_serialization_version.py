"""Synthetic metadata encoding revision and separate payload receipt."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_metadata_payload_serialization_version_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    original=[encode([label,d,t]) for label,d,t in zip(old["receipt_labels"],old["encoding_declarations"],tuples)]
    metadata=[dict(policy,length=len(b),source=src) for policy,b,src in zip(old["length_policies"],original,old["length_receipt_sources"])]
    expected=f["metadata_encoding"]
    meta_independent=[digest(encode([d,h])) for d,h in zip(expected,metadata)]
    payload_independent=list(map(digest,original))
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        raw=list(original)
        mp=list(meta_independent)
        pp=list(payload_independent)
        body=b"fictional document"
        observed_body=body
        if case=="version-bool": observed[0]["version"]=True
        if case=="missing-key": del observed[0]["encoding"]
        if case=="extra-key": observed[0]["alias"]="json-meta-A"
        if case=="encoding-alias": observed[0]["encoding"]="JSON-META-A"
        if case=="version-swapped": observed[0]["version"],observed[1]["version"]=observed[1]["version"],observed[0]["version"]
        if case=="payload-self-rehash": raw[0]+=b" "; pp[0]=digest(raw[0])
        if case=="payload-digest-swapped": pp.reverse()
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"encoding","version"} and type(d["encoding"]) is str and type(d["version"]) is int for d in observed)
        exact=typed and observed==expected
        raw_meta=[encode([d,h]) for d,h in zip(observed,metadata)]
        if case=="metadata-self-rehash": raw_meta[0]+=b" "; mp[0]=digest(raw_meta[0])
        meta_pin=typed and mp==meta_independent
        meta_match=typed and mp==list(map(digest,raw_meta))
        payload_pin=typed and pp==payload_independent
        payload_match=typed and pp==list(map(digest,raw))
        body_exact=observed_body==body
        strict=exact and meta_pin and meta_match and payload_pin and payload_match and body_exact
        for key,val in dict(cases=1,typed=typed,metadata_exact=exact,metadata_pin_exact=meta_pin,metadata_matches=meta_match,payload_pin_exact=payload_pin,payload_matches=payload_match,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
