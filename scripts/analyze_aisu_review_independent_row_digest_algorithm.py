"""Offline synthetic row algorithm declaration; no authority."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_row_digest_algorithm_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        declarations=copy.deepcopy(f["algorithms"])
        pins=list(f["expected_digests"])
        values=[b"a",b"b"]
        body=b"fictional document"
        observed_body=body
        if case=="algorithm-alias": declarations[0]["algorithm"]="SHA256"
        if case=="unsupported-algorithm": declarations[0]["algorithm"]="sha512"
        if case=="missing-algorithm": del declarations[0]["algorithm"]
        if case=="algorithm-type": declarations[0]["algorithm"]=True
        if case=="version-swapped": declarations[0]["version"],declarations[1]["version"]=declarations[1]["version"],declarations[0]["version"]
        if case=="version-type": declarations[0]["version"]=True
        if case=="digest-upper": pins[0]=pins[0].upper()
        if case=="self-rehash": values[0]=b"changed"; pins[0]=digest(values[0])
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"algorithm","version"} and type(d["algorithm"]) is str and type(d["version"]) is int for d in declarations)
        context=typed and declarations==f["algorithms"]
        exact=typed and pins==f["expected_digests"]
        matches=typed and all(d["algorithm"]=="sha256" for d in declarations) and pins==[digest(v) for v in values]
        body_exact=observed_body==body
        strict=context and exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context,digest_exact=exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
