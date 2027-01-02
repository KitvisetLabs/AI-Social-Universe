"""Synthetic independent schema migration edge declaration; no compatibility."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_independent_schema_migration_edge_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    assert hashlib.sha256(ref["raw"].encode("utf-8")).hexdigest()==ref["digest"]
    edge={"kind":"synthetic-schema-migration-declaration","from":ref["receipt_version"],"to":"synthetic-schema-receipt-v2","status":"declaration-only-not-tested","compatibility":None,"source":{"revision":"R325","path":"research/architecture/aisu_review_city_game_schema_raw_digest_version_fixture.json","blob":"8537554d1ee6001a8637209eae0327931676b2c4","digest":ref["digest"]},"ordinal":0}
    enc=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    expected=dict(edge=edge,digest=hashlib.sha256(enc(edge)).hexdigest())
    decisions={}
    for c in f["cases"]:
        decisions[c["id"]]="synthetic-match" if enc(c["receipt"])==enc(expected) else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,compatibility=None,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
