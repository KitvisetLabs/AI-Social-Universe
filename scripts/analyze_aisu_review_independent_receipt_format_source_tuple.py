"""Synthetic source tuple framing, not real authorization."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def encode(row): return json.dumps(row,ensure_ascii=False,separators=(",",":"))
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_receipt_format_source_tuple_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    fields=f["tuple_fields"]
    expected=json.loads(prior)["format_sources"]
    independent=[digest(encode([row[k] for k in fields])) for row in expected]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="boundary-moved": observed[0]["source_path"]=observed[0]["source_namespace"][-1]+observed[0]["source_path"]; observed[0]["source_namespace"]=observed[0]["source_namespace"][:-1]
        if case=="order-swapped": observed[0]["source_namespace"],observed[0]["source_path"]=observed[0]["source_path"],observed[0]["source_namespace"]
        if case=="missing-field": del observed[0]["source_path"]
        if case=="extra-field": observed[0]["alias"]="format/A.json"
        if case=="boolean-field": observed[0]["source_revision"]=True
        if case=="empty-field": observed[0]["source_namespace"]=""
        if case=="revision-alias": observed[0]["source_revision"]="REVISION-A"
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)==set(fields) and all(type(v) is str for v in d.values()) for d in observed)
        context_exact=typed and observed==expected
        naive=typed and ["".join(row[k] for k in fields) for row in observed]==["".join(row[k] for k in fields) for row in expected]
        raw=[encode([row.get(k) for k in fields]) for row in observed]
        if case=="whitespace-rehash": raw[0]+=" "; pins[0]=digest(raw[0])
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,naive_equal=naive,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
