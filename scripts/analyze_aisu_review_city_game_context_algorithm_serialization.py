"""Synthetic independent context algorithm and serialization declaration."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError("duplicate")
        out[k]=v
    return out
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_context_algorithm_serialization_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    manifest=dict(algorithm="sha256",serialization="utf8-json-canonical-v1",scope="synthetic-field-context-batch",revision="R314",field_count=len(ref["fields"]),frame_digest=ref["frame_digest"],fields=ref["fields"])
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    expected=encode(manifest); digest=hashlib.sha256(expected.encode("utf-8")).hexdigest()
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        try:
            decoded=json.loads(x["raw"],object_pairs_hook=unique)
            match=set(x)=={"raw","digest"} and x["raw"]==expected==encode(decoded) and x["digest"]==digest
        except (ValueError,TypeError,KeyError): match=False
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,fields=len(ref["fields"]),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
