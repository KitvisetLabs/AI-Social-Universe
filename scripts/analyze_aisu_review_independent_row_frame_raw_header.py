"""Strict raw vs decoded frame header; synthetic only."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def reject_duplicate(pairs):
    result={}
    for key,value in pairs:
        if key in result: raise ValueError("duplicate")
        result[key]=value
    return result
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_row_frame_raw_header_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        raw=list(f["raw_headers"])
        body=b"fictional document"
        observed_body=body
        if case=="whitespace": raw[0]=raw[0].replace(":",": ",1)
        if case=="order": raw[0]=json.dumps(json.loads(raw[0]),sort_keys=True,separators=(",",":"))
        if case=="escape": raw[0]=raw[0].replace("record-A","record-\\u0041")
        if case=="duplicate": raw[0]=raw[0][:-1]+',"schema":"frame-A"}'
        if case=="extra-key": raw[0]=raw[0][:-1]+',"alias":"frame-A"}'
        if case=="version-bool": raw[0]=raw[0].replace('"version":1','"version":true')
        if case=="body-mutated": observed_body+=b"!"
        if case=="headers-swapped": raw.reverse()
        if case=="trailing": raw[0]+="!"
        try:
            decoded=[json.loads(t,object_pairs_hook=reject_duplicate) for t in raw]
            parsed=True
        except ValueError:
            decoded=[]; parsed=False
        typed=parsed and all(set(d)=={"name","schema","version","length"} and type(d["name"]) is str and type(d["schema"]) is str and type(d["version"]) is int and type(d["length"]) is int for d in decoded)
        projection=typed and decoded==f["headers"]
        exact=raw==f["raw_headers"]
        body_exact=observed_body==body
        strict=projection and exact and body_exact
        for key,val in dict(cases=1,parsed=parsed,typed=typed,projection_exact=projection,raw_exact=exact,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
