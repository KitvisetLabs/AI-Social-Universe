"""Synthetic metadata source tuple frame and evidence classification."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_metadata_tuple_frame_evidence_class_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[list(t) for t in zip(old["metadata_namespaces"],old["frame_length_sources"],old["frame_length_revisions"])]
    expected=f["frame_declarations"]
    independent=[digest(encode([d,t])) for d,t in zip(expected,tuples)]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="version-float": observed[0]["version"]=1.0
        if case=="missing-key": del observed[0]["schema"]
        if case=="extra-key": observed[0]["alias"]="source-tuple-json"
        if case=="claim-real": observed[0]["evidence_class"]="real"
        if case=="version-swapped": observed[0]["version"],observed[1]["version"]=observed[1]["version"],observed[0]["version"]
        if case=="schema-alias": observed[0]["schema"]="SOURCE-TUPLE-JSON"
        if case=="class-self-rehash": observed[0]["evidence_class"]="real"
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"schema","version","evidence_class"} and type(d["version"]) is int and type(d["schema"]) is str and type(d["evidence_class"]) is str for d in observed)
        exact=typed and observed==expected
        raw=[encode([d,t]) for d,t in zip(observed,tuples)]
        if case=="class-self-rehash": pins[0]=digest(raw[0])
        if case=="lexical-whitespace": raw[0]+=b" "
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=exact,pin_exact=pin_exact,witness_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
