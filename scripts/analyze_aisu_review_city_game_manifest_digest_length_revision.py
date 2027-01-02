"""Synthetic exact manifest digest and independently pinned revision/length."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_manifest_digest_length_revision_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    raw=ref["raw"].encode("utf-8")
    assert hashlib.sha256(raw).hexdigest()==ref["digest"]
    expected=dict(source_revision="R315",source_blob="5f5c25781f851f3a705889ab0f64b00d084eeaae",source_path="research/architecture/aisu_review_city_game_context_algorithm_serialization_fixture.json",algorithm="sha256",length_unit="utf8-bytes",length=len(raw),digest=ref["digest"],raw=ref["raw"])
    assert f["prior_path"]==expected["source_path"] and f["prior_blob"]==expected["source_blob"]
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        match=type(x["length"]) is int and x==expected and hashlib.sha256(x["raw"].encode("utf-8")).hexdigest()==expected["digest"]
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,manifest_bytes=len(raw),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
