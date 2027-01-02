"""Synthetic independent raw envelope digest and byte length."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_raw_envelope_hash_length_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    refs={c["id"]:c["raw"] for c in old["cases"] if old["expected"]["decisions"][c["id"]]=="synthetic-match"}
    independent={"ordered-exact":"ordered-exact","multiset-exact":"multiset-exact","multiset-permute":"multiset-permute","length-as-string":"ordered-exact","wrong-length":"ordered-exact","wrong-algorithm":"ordered-exact","wrong-encoding":"ordered-exact","uppercase-digest":"ordered-exact","self-hash-whitespace":"ordered-exact","self-hash-scope":"ordered-exact","reference-swap":"ordered-exact","extra-field":"ordered-exact"}
    assert f["policy"]==independent
    decisions={}
    for c in f["cases"]:
        rid=independent[c["id"]]; ref=refs[rid].encode("utf-8")
        x=c["receipt"]
        match=set(x)=={"reference_id","raw","algorithm","encoding","length_bytes","digest"} and x["reference_id"]==rid and x["algorithm"]=="sha256" and x["encoding"]=="utf8" and type(x["length_bytes"]) is int and type(x["raw"]) is str and type(x["digest"]) is str
        if match:
            candidate=x["raw"].encode("utf-8")
            match=x["length_bytes"]==len(ref)==len(candidate) and x["digest"]==hashlib.sha256(ref).hexdigest()==hashlib.sha256(candidate).hexdigest() and candidate==ref
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
