"""Synthetic independent metadata/payload context witness."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_metadata_payload_context_witness_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    original=[encode([label,d,t]) for label,d,t in zip(old["receipt_labels"],old["encoding_declarations"],tuples)]
    metadata=[dict(policy,length=len(b),source=src) for policy,b,src in zip(old["length_policies"],original,old["length_receipt_sources"])]
    expected=[{"channel":channel,"path":src if channel=="metadata" else row["source_path"],"revision":row["source_revision"],"digest":digest(encode([decl,meta]) if channel=="metadata" else b)} for channel in f["witness_channels"] for src,row,decl,meta,b in zip(old["length_receipt_sources"],old["format_sources"],old["metadata_encoding"],metadata,original)]
    independent=[digest(encode(w)) for w in expected]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="channel-swapped": observed[0]["channel"],observed[2]["channel"]=observed[2]["channel"],observed[0]["channel"]
        if case=="path-alias": observed[0]["path"]=observed[0]["path"].upper()
        if case=="revision-bool": observed[0]["revision"]=True
        if case=="missing-key": del observed[0]["path"]
        if case=="extra-key": observed[0]["alias"]="metadata"
        if case=="metadata-context-rehash": observed[0]["path"]=observed[0]["path"].upper(); pins[0]=digest(encode(observed[0]))
        if case=="payload-context-rehash": observed[2]["revision"]="REVISION-A"; pins[2]=digest(encode(observed[2]))
        if case=="witness-digest-swapped": pins[0],pins[2]=pins[2],pins[0]
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"channel","path","revision","digest"} and all(type(v) is str for v in d.values()) for d in observed)
        exact=typed and observed==expected
        pin_exact=typed and pins==independent
        matches=typed and pins==[digest(encode(w)) for w in observed]
        body_exact=observed_body==body
        strict=exact and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=exact,pin_exact=pin_exact,witness_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
