"""Synthetic source tuple encoding declaration and version."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def encode(decl,tuple_values): return json.dumps([decl,tuple_values],ensure_ascii=False,sort_keys=True,separators=(",",":"))
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_source_tuple_encoding_version_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    expected=f["encoding_declarations"]
    independent=[digest(encode(d,t)) for d,t in zip(expected,tuples)]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        values=copy.deepcopy(tuples)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="encoding-alias": observed[0]["encoding"]="JSON-ARRAY-V1"
        if case=="version-swapped": observed[0]["version"],observed[1]["version"]=observed[1]["version"],observed[0]["version"]
        if case=="version-bool": observed[0]["version"]=True
        if case=="missing-key": del observed[0]["encoding"]
        if case=="extra-key": observed[0]["alias"]="json-array-v1"
        if case=="tuple-order": values[0].reverse()
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"encoding","version"} and type(d["encoding"]) is str and type(d["version"]) is int for d in observed)
        context_exact=typed and observed==expected
        tuple_exact=typed and values==tuples
        raw=[encode(d,t) for d,t in zip(observed,values)]
        if case=="self-rehash": raw[0]+=" "; pins[0]=digest(raw[0])
        if case=="raw-whitespace": raw[0]+=" "
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and tuple_exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,tuple_exact=tuple_exact,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
