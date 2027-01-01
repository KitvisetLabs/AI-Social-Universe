"""Synthetic independent witness frame byte-length declaration."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_witness_frame_version_length_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    original=[encode([label,d,t]) for label,d,t in zip(old["receipt_labels"],old["encoding_declarations"],tuples)]
    metadata=[dict(policy,length=len(b),source=src) for policy,b,src in zip(old["length_policies"],original,old["length_receipt_sources"])]
    witnesses=[[channel,src if channel=="metadata" else row["source_path"],row["source_revision"],digest(encode([decl,meta]) if channel=="metadata" else b)] for channel in old["witness_channels"] for src,row,decl,meta,b in zip(old["length_receipt_sources"],old["format_sources"],old["metadata_encoding"],metadata,original)]
    expected_frame=old["frame_policies"]
    expected_raw=[encode([d,w]) for d,w in zip(expected_frame,witnesses)]
    expected=[dict(d,unit=f["length_unit"],length=len(b)) for d,b in zip(expected_frame,expected_raw)]
    independent=list(map(digest,expected_raw))
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="length-float": observed[0]["length"]=float(observed[0]["length"])
        if case=="missing-key": del observed[0]["length"]
        if case=="extra-key": observed[0]["alias"]="octets"
        if case=="length-increment": observed[0]["length"]+=1
        if case=="unit-alias": observed[0]["unit"]="OCTETS"
        if case=="frame-alias": observed[0]["frame"]="METADATA-TUPLE"
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"frame","version","unit","length"} and type(d["frame"]) is str and type(d["version"]) is int and type(d["unit"]) is str and type(d["length"]) is int for d in observed)
        context_exact=typed and [{k:v for k,v in d.items() if k!="length"} for d in observed]==[{k:v for k,v in d.items() if k!="length"} for d in expected]
        raw=[encode([{"frame":d["frame"],"version":d["version"]},w]) for d,w in zip(observed,witnesses)]
        if case=="append-self-rehash": raw[0]+=b" "; observed[0]["length"]=len(raw[0]); pins[0]=digest(raw[0])
        if case=="raw-append": raw[0]+=b" "
        length_exact=typed and [d["length"] for d in observed]==[d["length"] for d in expected]
        length_matches=typed and all(d["unit"]=="octets" and d["length"]==len(b) for d,b in zip(observed,raw))
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=context_exact and length_exact and length_matches and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context_exact,length_exact=length_exact,length_matches=length_matches,pin_exact=pin_exact,witness_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
