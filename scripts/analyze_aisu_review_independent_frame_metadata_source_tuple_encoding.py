"""Synthetic independent metadata source tuple lexical framing."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_frame_metadata_source_tuple_encoding_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    expected=[list(t) for t in zip(old["metadata_namespaces"],old["frame_length_sources"],old["frame_length_revisions"])]
    independent=[digest(encode(w)) for w in expected]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="boundary-moved": observed[0][1]=observed[0][0][-1]+observed[0][1]; observed[0][0]=observed[0][0][:-1]
        if case=="path-alias": observed[0][1]="./"+observed[0][1]
        if case=="revision-swapped": observed[0][2],observed[1][2]=observed[1][2],observed[0][2]
        if case=="missing-member": observed[0].pop()
        if case=="extra-member": observed[0].append("alias")
        if case=="boolean-member": observed[0][2]=True
        if case=="body-mutated": observed_body+=b"!"
        typed=all(len(d)==len(f["metadata_tuple_fields"]) and all(type(v) is str for v in d) for d in observed)
        exact=typed and observed==expected
        naive=typed and ["".join(d) for d in observed]==["".join(d) for d in expected]
        raw=list(map(encode,observed))
        if case=="self-rehash": raw[0]+=b" "; pins[0]=digest(raw[0])
        if case=="lexical-escape": raw[0]=raw[0].replace(b"scope",b"\\u0073cope",1)
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=exact,naive_equal=naive,pin_exact=pin_exact,witness_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
