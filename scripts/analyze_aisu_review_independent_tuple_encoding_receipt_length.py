"""Synthetic encoding receipt length: UTF-8 byte count versus code points."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(label,decl,values): return json.dumps([label,decl,values],ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_tuple_encoding_receipt_length_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    labels=f["receipt_labels"]
    original=[encode(label,d,t) for label,d,t in zip(labels,old["encoding_declarations"],tuples)]
    expected=[{"label":label,"length":len(b)} for label,b in zip(labels,original)]
    independent=list(map(digest,original))
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="codepoint-length": observed[0]["length"]=len(original[0].decode("utf-8"))
        if case=="length-float": observed[0]["length"]=float(observed[0]["length"])
        if case=="length-bool": observed[0]["length"]=True
        if case=="missing-length": del observed[0]["length"]
        if case=="extra-key": observed[0]["alias"]="source-A"
        if case=="label-alias": observed[0]["label"]=observed[0]["label"].lower()
        if case=="label-swapped": observed[0]["label"],observed[1]["label"]=observed[1]["label"],observed[0]["label"]
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"label","length"} and type(d["label"]) is str and type(d["length"]) is int for d in observed)
        context_exact=typed and [d["label"] for d in observed]==labels
        length_exact=typed and [d["length"] for d in observed]==[d["length"] for d in expected]
        raw=[encode(row["label"],d,t) for row,d,t in zip(observed,old["encoding_declarations"],tuples)]
        if case=="self-rehash": raw[0]+=b" "; pins[0]=digest(raw[0])
        length_matches=typed and [d["length"] for d in observed]==list(map(len,raw))
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and length_exact and length_matches and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,length_exact=length_exact,length_matches=length_matches,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
