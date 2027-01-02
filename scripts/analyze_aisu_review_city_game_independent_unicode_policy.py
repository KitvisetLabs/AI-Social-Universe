"""Synthetic independent raw and normalized Unicode evidence projections."""
import json,hashlib,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_independent_unicode_policy_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    refs={c["id"]:c["receipt"] for c in old["cases"] if old["expected"]["decisions"][c["id"]]=="synthetic-match"}
    bindings={"raw-composed":["composed","raw"],"raw-decomposed":["decomposed","raw"],"nfc-decomposed":["decomposed","NFC"],"nfd-composed":["composed","NFD"],"self-policy":["composed","raw"],"normalized-raw":["decomposed","NFC"],"projection-alias":["decomposed","raw"],"wrong-projected-digest":["composed","NFD"],"reference-swap":["composed","raw"],"unknown-policy":["composed","raw"],"typed-policy":["composed","raw"],"missing-raw":["decomposed","NFC"]}
    assert f["bindings"]==bindings
    digest=lambda value:hashlib.sha256(value.encode("utf-8")).hexdigest()
    decisions={}
    for c in f["cases"]:
        label,p=bindings[c["id"]]; ref=refs[label]; original=ref["raw"]
        projection=original if p=="raw" else unicodedata.normalize(p,original)
        expected=dict(reference_id=label,policy=p,raw=original,raw_digest=digest(original),projected=projection,projected_digest=digest(projection))
        assert expected["raw_digest"]==ref["digest"]
        decisions[c["id"]]="synthetic-match" if c["receipt"]==expected else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
