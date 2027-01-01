"""Synthetic metadata/payload witness tuple framing."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_metadata_payload_witness_tuple_frame_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    original=[encode([label,d,t]) for label,d,t in zip(old["receipt_labels"],old["encoding_declarations"],tuples)]
    metadata=[dict(policy,length=len(b),source=src) for policy,b,src in zip(old["length_policies"],original,old["length_receipt_sources"])]
    expected=[[channel,src if channel=="metadata" else row["source_path"],row["source_revision"],digest(encode([decl,meta]) if channel=="metadata" else b)] for channel in old["witness_channels"] for src,row,decl,meta,b in zip(old["length_receipt_sources"],old["format_sources"],old["metadata_encoding"],metadata,original)]
    independent=[digest(encode(w)) for w in expected]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="boundary-moved": observed[0][1]=observed[0][0][-1]+observed[0][1]; observed[0][0]=observed[0][0][:-1]
        if case=="channel-swapped": observed[0][0],observed[2][0]=observed[2][0],observed[0][0]
        if case=="path-swapped": observed[0][1],observed[1][1]=observed[1][1],observed[0][1]
        if case=="missing-member": observed[0].pop()
        if case=="extra-member": observed[0].append("alias")
        if case=="boolean-member": observed[0][2]=True
        if case=="body-mutated": observed_body+=b"!"
        typed=all(len(d)==len(f["witness_fields"]) and all(type(v) is str for v in d) for d in observed)
        exact=typed and observed==expected
        naive=typed and ["".join(d) for d in observed]==["".join(d) for d in expected]
        raw=list(map(encode,observed))
        if case=="self-rehash": raw[0]+=b" "; pins[0]=digest(raw[0])
        if case=="escaped-member": raw[0]=raw[0].replace(b"metadata",b"\\u006detadata",1)
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=exact,naive_equal=naive,pin_exact=pin_exact,witness_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
