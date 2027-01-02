"""Synthetic independent policy and batch serialization comparator."""
import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError("duplicate")
        out[k]=v
    return out
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_policy_batch_serialization_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    rows=next(c["rows"] for c in old["cases"] if c["id"]=="ordered-exact")
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    independent={"ordered-exact":"ordered","multiset-exact":"multiset","multiset-permute":"multiset","ordered-permute":"ordered","scope-swap":"ordered","unknown-format":"ordered","noncanonical-whitespace":"ordered","duplicate-field":"ordered","policy-swap":"ordered","duplicate-row":"multiset","unknown-field":"ordered","typed-revision":"ordered"}
    assert f["policy"]==independent
    decisions={}
    for c in f["cases"]:
        p=independent[c["id"]]
        try: x=json.loads(c["raw"],object_pairs_hook=unique)
        except ValueError:
            decisions[c["id"]]="held"; continue
        ref=dict(scope="synthetic-association-batch",revision="R304",serialization="utf8-json-canonical-v1",policy=p,rows=rows)
        match=type(x) is dict and encode(x)==c["raw"] and set(x)==set(ref) and all(encode(x[k])==encode(ref[k]) for k in ref if k!="rows")
        if match:
            match=(encode(x["rows"])==encode(rows) if p=="ordered" else Counter(map(encode,x["rows"]))==Counter(map(encode,rows)))
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
