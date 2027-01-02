"""Synthetic population/evidence scope; no real people or forecast."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_city_game_population_evidence_scope_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[list(t) for t in zip(old["metadata_namespaces"],old["frame_length_sources"],old["frame_length_revisions"])]
    expected=f["populations"]
    independent=[digest(encode([d,t,p])) for d,t,p in zip(old["frame_declarations"],tuples,expected)]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="missing-population": del observed[0]["population"]
        if case=="count-bool": observed[0]["count"]=True
        if case=="extra-key": observed[0]["alias"]="toy-group-1"
        if case=="group-swapped": observed[0]["population"],observed[1]["population"]=observed[1]["population"],observed[0]["population"]
        if case=="scope-promoted": observed[0]["scope"]="actual-city"
        if case=="count-increment": observed[0]["count"]+=1
        if case=="self-rehash": observed[0]["evidence_class"]="observed"
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"population","count","evidence_class","scope"} and type(d["count"]) is int and all(type(v) is str for k,v in d.items() if k!="count") for d in observed)
        exact=typed and observed==expected
        raw=[encode([d,t,p]) for d,t,p in zip(old["frame_declarations"],tuples,observed)]
        if case=="self-rehash": pins[0]=digest(raw[0])
        if case=="lexical-whitespace": raw[0]+=b" "
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=exact,pin_exact=pin_exact,witness_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
