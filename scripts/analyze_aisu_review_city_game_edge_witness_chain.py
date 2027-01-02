"""Synthetic two-edge independent migration witness chain, no compatibility."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_edge_witness_chain_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); p=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    enc=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    digest=lambda x:hashlib.sha256(enc(x)).hexdigest()
    assert digest(p["edge"])==p["digest"]
    second={"kind":"synthetic-schema-migration-declaration","from":p["edge"]["to"],"to":"synthetic-schema-receipt-v3","status":"declaration-only-not-tested","compatibility":None,"source":{"revision":"R326","path":"research/architecture/aisu_review_city_game_independent_schema_migration_edge_fixture.json","blob":"c9f8e114d9df153efd121bbe252f27fbec186e1a","digest":p["digest"]},"ordinal":1}
    rows=[dict(edge=p["edge"],witness=p["digest"],predecessor_witness=None),dict(edge=second,witness=digest(second),predecessor_witness=p["digest"])]
    chain=dict(chain_schema="synthetic-migration-chain-v1",edges=rows); expected=dict(chain=chain,digest=digest(chain))
    decisions={}
    for c in f["cases"]:
        decisions[c["id"]]="synthetic-match" if enc(c["receipt"])==enc(expected) else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,edge_count=len(rows),compatibility=None,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
