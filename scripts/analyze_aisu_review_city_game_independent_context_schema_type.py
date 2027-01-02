"""Synthetic independent context field and endpoint type schema."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError("duplicate")
        out[k]=v
    return out
def valid(x,decl):
    kinds={"str":str,"int":int,"object":dict}
    return type(x) is dict and set(x)==set(decl) and all(type(x[k]) is kinds[v] for k,v in decl.items())
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_independent_context_schema_type_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    policy={"schema_id":"synthetic-edge-context-v1","field_types":{"schema":"str","graph_digest":"str","ordinal":"int","relation_type":"str","from":"object","to":"object","witness":"str"},"endpoint_types":{"id":"str","evidence_digest":"str"},"extra_fields":"reject","duplicate_keys":"reject"}
    source=json.loads(ref["raw"],object_pairs_hook=unique)
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    decisions={}
    expected=dict(schema_policy=policy,context=source,raw=ref["raw"],digest=ref["byte_digest"])
    for c in f["cases"]:
        x=c["receipt"]
        try:
            decoded=json.loads(x["raw"],object_pairs_hook=unique)
            match=valid(decoded,policy["field_types"]) and all(valid(decoded[k],policy["endpoint_types"]) for k in ("from","to")) and encode(decoded)==x["raw"] and encode(x)==encode(expected) and hashlib.sha256(x["raw"].encode("utf-8")).hexdigest()==expected["digest"]
        except (ValueError,TypeError,KeyError): match=False
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,context_fields=len(policy["field_types"]),endpoint_fields=len(policy["endpoint_types"]),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
