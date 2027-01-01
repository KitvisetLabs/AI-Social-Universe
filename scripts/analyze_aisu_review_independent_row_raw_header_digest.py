"""Synthetic raw header digest derives from independent prior fixture."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_row_raw_header_digest_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    expected=json.loads(prior)["raw_headers"]
    independent=list(map(digest,expected))
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        raw=list(f["raw_headers"])
        pins=list(independent)
        body=b"fictional document"
        observed_body=body
        if case=="whitespace": raw[0]=raw[0].replace(":",": ",1)
        if case=="whitespace-rehash": raw[0]=raw[0].replace(":",": ",1); pins[0]=digest(raw[0])
        if case=="order": raw[0]=json.dumps(json.loads(raw[0]),sort_keys=True,separators=(",",":"))
        if case=="digest-swapped": pins.reverse()
        if case=="digest-alias": pins[0]=pins[0].upper()
        if case=="digest-bool": pins[0]=True
        if case=="missing-digest": pins.pop()
        if case=="body-mutated": observed_body+=b"!"
        if case=="headers-swapped": raw.reverse()
        typed=len(pins)==len(expected) and all(type(p) is str for p in pins)
        pin_exact=typed and pins==independent
        matches=typed and pins==list(map(digest,raw))
        exact=raw==expected
        body_exact=observed_body==body
        strict=pin_exact and matches and exact and body_exact
        for key,val in dict(cases=1,typed=typed,pin_exact=pin_exact,payload_matches=matches,raw_exact=exact,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
