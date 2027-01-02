"""Synthetic independent raw schema declaration digest and receipt version."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_schema_raw_digest_version_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    raw=ref["raw"].encode("utf-8")
    assert hashlib.sha256(raw).hexdigest()==ref["digest"]
    expected=dict(receipt_version="synthetic-schema-receipt-v1",source_revision="R324",source_path="research/architecture/aisu_review_city_game_schema_revision_serialization_fixture.json",source_blob="c705305267bc4cf84fe54f6ec446ac770038df17",encoding="utf8",algorithm="sha256",byte_length=len(raw),digest=ref["digest"],raw=ref["raw"])
    assert f["prior_path"]==expected["source_path"] and f["prior_blob"]==expected["source_blob"]
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        match=type(x["byte_length"]) is int and type(x["receipt_version"]) is str and type(x["digest"]) is str and x==expected and hashlib.sha256(x["raw"].encode("utf-8")).hexdigest()==expected["digest"]
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,schema_bytes=len(raw),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
