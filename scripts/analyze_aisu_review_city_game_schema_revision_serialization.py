"""Synthetic independent schema revision and declaration serialization."""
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
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_schema_revision_serialization_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); ref=next(c["receipt"] for c in old["cases"] if c["id"]=="exact")
    expected=dict(declaration_revision="R323",schema_serialization="utf8-json-canonical-v1",source_blob="aba69bd3f2ec015748eea6515abe271bdb950766",context_digest=ref["digest"],policy=ref["schema_policy"])
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    raw=encode(expected); digest=hashlib.sha256(raw.encode("utf-8")).hexdigest()
    decisions={}
    for c in f["cases"]:
        x=c["receipt"]
        try:
            parsed=json.loads(x["raw"],object_pairs_hook=unique)
            match=set(x)=={"raw","digest"} and x["raw"]==raw==encode(parsed) and x["digest"]==digest
        except (ValueError,KeyError,TypeError):match=False
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
