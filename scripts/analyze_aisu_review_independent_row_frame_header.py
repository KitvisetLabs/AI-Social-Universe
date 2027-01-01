"""Offline synthetic independent frame header declaration."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_row_frame_header_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        headers=copy.deepcopy(f["headers"])
        pins=list(f["expected_digests"])
        values=[b"a",b"b"]
        body=b"fictional document"
        observed_body=body
        if case=="name-alias": headers[0]["name"]="RECORD-A"
        if case=="schema-swapped": headers[0]["schema"],headers[1]["schema"]=headers[1]["schema"],headers[0]["schema"]
        if case=="version-swapped": headers[0]["version"],headers[1]["version"]=headers[1]["version"],headers[0]["version"]
        if case=="version-bool": headers[0]["version"]=True
        if case=="missing-header": del headers[0]["schema"]
        if case=="extra-key": headers[0]["alias"]="frame-A"
        if case=="wrong-length": headers[0]["length"]+=1
        if case=="append-self-rehash": values[0]+=b"\n"; pins[0]=digest(values[0])
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"name","schema","version","length"} and type(d["name"]) is str and type(d["schema"]) is str and type(d["version"]) is int and type(d["length"]) is int for d in headers)
        exact=typed and headers==f["headers"]
        matches=typed and [d["length"] for d in headers]==[len(v) for v in values]
        digest_exact=typed and pins==f["expected_digests"]
        body_exact=observed_body==body
        strict=exact and matches and digest_exact and pins==[digest(v) for v in values] and body_exact
        for key,val in dict(cases=1,typed=typed,header_exact=exact,length_matches=matches,digest_exact=digest_exact,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
