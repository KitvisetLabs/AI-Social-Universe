"""Offline synthetic documentary serialization comparator."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_row_serialization_policy_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        declarations=copy.deepcopy(f["policies"])
        pins=list(f["expected_digests"])
        values=[b"a",b"b"]
        body=b"fictional document"
        observed_body=body
        if case=="serialization-alias": declarations[0]["serialization"]="RAW-V1"
        if case=="serialization-swapped": declarations[0]["serialization"],declarations[1]["serialization"]=declarations[1]["serialization"],declarations[0]["serialization"]
        if case=="version-bool": declarations[0]["version"]=True
        if case=="missing-key": del declarations[0]["serialization"]
        if case=="raw-suffix": values[0]+=b"\n"
        if case=="self-rehash": values[0]+=b"\n"; pins[0]=digest(values[0])
        if case=="digest-swapped": pins.reverse()
        if case=="body-mutated": observed_body+=b"!"
        if case=="extra-key": declarations[0]["alias"]="raw-v1"
        typed=all(set(d)=={"serialization","version"} and type(d["serialization"]) is str and type(d["version"]) is int for d in declarations)
        context=typed and declarations==f["policies"]
        exact=typed and pins==f["expected_digests"]
        matches=context and pins==[digest(v) for v in values]
        body_exact=observed_body==body
        strict=context and exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context,digest_exact=exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
