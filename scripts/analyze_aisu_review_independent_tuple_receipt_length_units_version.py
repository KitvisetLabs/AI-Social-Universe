"""Synthetic encoding receipt unit/version independent declaration."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def encode(label,decl,values): return json.dumps([label,decl,values],ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_tuple_receipt_length_units_version_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    tuples=[[row[k] for k in old["tuple_fields"]] for row in old["format_sources"]]
    original=[encode(label,d,t) for label,d,t in zip(old["receipt_labels"],old["encoding_declarations"],tuples)]
    expected=[dict(policy,length=len(b)) for policy,b in zip(f["length_policies"],original)]
    independent=list(map(digest,original))
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        raw=list(original)
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="codepoint-policy": observed[0]["unit"]="codepoints"; observed[0]["length"]=len(raw[0].decode("utf-8"))
        if case=="codepoint-only": observed[0]["length"]=len(raw[0].decode("utf-8"))
        if case=="unit-alias": observed[0]["unit"]="OCTETS"
        if case=="version-swapped": observed[0]["version"],observed[1]["version"]=observed[1]["version"],observed[0]["version"]
        if case=="version-bool": observed[0]["version"]=True
        if case=="missing-unit": del observed[0]["unit"]
        if case=="extra-key": observed[0]["alias"]="octets"
        if case=="self-rehash": raw[0]+=b" "; observed[0]["length"]=len(raw[0]); pins[0]=digest(raw[0])
        if case=="body-mutated": observed_body+=b"!"
        typed=all(set(d)=={"unit","version","length"} and type(d["unit"]) is str and type(d["version"]) is int and type(d["length"]) is int for d in observed)
        policy_exact=typed and [{k:v for k,v in d.items() if k!="length"} for d in observed]==f["length_policies"]
        length_exact=typed and [d["length"] for d in observed]==[d["length"] for d in expected]
        length_matches=typed and all(d["unit"] in ("octets","codepoints") and d["length"]==(len(b) if d["unit"]=="octets" else len(b.decode("utf-8"))) for d,b in zip(observed,raw))
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        body_exact=observed_body==body
        strict=policy_exact and length_exact and length_matches and pin_exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,policy_exact=policy_exact,length_exact=length_exact,length_matches=length_matches,pin_exact=pin_exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
