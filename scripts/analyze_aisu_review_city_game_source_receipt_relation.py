"""Synthetic independently pinned predecessor/subject source receipt relation."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_source_receipt_relation_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    predecessor=dict(repository="KitvisetLabs/AI-Social-Universe",commit="c0197e9e7e82b0019fe2a514a3392e4eb4f21278",path="research/architecture/aisu_review_city_game_manifest_digest_length_revision_fixture.json",blob="49a324d1dc1e3dcd6129c8488f62afc1cc6306de")
    assert f["prior_path"]==predecessor["path"] and f["prior_blob"]==predecessor["blob"]
    subject=dict(source_revision=ref["source_revision"],source_path=ref["source_path"],source_blob=ref["source_blob"],manifest_digest=ref["digest"],manifest_length=ref["length"])
    original=(ROOT/subject["source_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(original)).encode()+b"\0"+original).hexdigest()==subject["source_blob"]
    relation=dict(kind="synthetic-receipt-relation",revision="R316",predecessor=predecessor,subject=subject)
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    expected=dict(relation=relation,witness=hashlib.sha256(encode(relation)).hexdigest())
    decisions={}
    for c in f["cases"]:
        decisions[c["id"]]="synthetic-match" if encode(c["receipt"])==encode(expected) else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
