"""Offline synthetic row source digest bounds."""
from pathlib import Path
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def digest(b): return hashlib.sha256(b).hexdigest()
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_pair_table_row_digest_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        rows=copy.deepcopy(f["rows"])
        values=[b"a",b"b"]
        pins=list(f["expected_digests"])
        body=b"fictional document"
        observed_body=body
        if case=="payload-swapped": values.reverse()
        if case=="digest-swapped": pins.reverse()
        if case=="self-rehash": values[0]=b"changed"; pins[0]=digest(values[0])
        if case=="digest-upper": pins[0]=pins[0].upper()
        if case=="missing-digest": pins.pop()
        if case=="digest-type": pins[0]=True
        if case=="source-alias": rows[0]["source"]="TEMPLATE-A"
        if case=="body-mutated": observed_body+=b"!"
        typed=len(pins)==len(rows) and all(type(p) is str for p in pins)
        context=typed and rows==f["rows"]
        exact=typed and pins==f["expected_digests"]
        matches=typed and pins==[digest(v) for v in values]
        body_exact=observed_body==body
        strict=context and exact and matches and body_exact
        for key,val in dict(cases=1,typed=typed,context_exact=context,digest_exact=exact,payload_matches=matches,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
