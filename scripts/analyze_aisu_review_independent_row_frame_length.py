"""Offline synthetic row frame independent declaration."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_row_frame_length_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        frames=copy.deepcopy(f["frames"])
        pins=list(f["expected_digests"])
        values=[b"a",b"b"]
        body=b"fictional document"
        observed_body=body
        if case=="offset-swapped": frames[0]["offset"],frames[1]["offset"]=frames[1]["offset"],frames[0]["offset"]
        if case=="length-bool": frames[0]["length"]=True
        if case=="length-float": frames[0]["length"]=1.0
        if case=="missing-key": del frames[0]["offset"]
        if case=="extra-key": frames[0]["alias"]=0
        if case=="offset-string": frames[0]["offset"]="0"
        if case=="length-increment": frames[0]["length"]+=1
        if case=="append-self-rehash": values[0]+=b"\n"; pins[0]=digest(values[0])
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"offset","length"} and type(d["offset"]) is int and type(d["length"]) is int for d in frames)
        exact=typed and frames==f["frames"]
        actual=[{"offset":sum(len(v) for v in values[:i]),"length":len(value)} for i,value in enumerate(values)]
        matches=typed and frames==actual
        digest_exact=typed and pins==f["expected_digests"]
        body_exact=observed_body==body
        strict=exact and matches and digest_exact and pins==[digest(v) for v in values] and body_exact
        for key,val in dict(cases=1,typed=typed,frame_exact=exact,frame_matches=matches,digest_exact=digest_exact,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
