"""Synthetic independent ordered or exact multiset association comparator."""
import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_independent_order_multiset_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    canonical=next(c["rows"] for c in old["cases"] if c["id"]=="exact")
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    independent={"ordered-exact":"ordered","multiset-exact":"multiset","ordered-reorder":"ordered","multiset-reorder":"multiset","ordered-duplicate":"ordered","multiset-duplicate":"multiset","multiset-replace":"multiset","self-policy-swap":"ordered","unknown-policy":"ordered","typed-revision":"ordered","multiset-extra-field":"multiset","multiset-omit":"multiset"}
    assert f["policy"]==independent
    decisions={}
    for c in f["cases"]:
        p=independent.get(c["id"])
        match=set(c)=={"id","revision","policy","rows"} and type(c["revision"]) is str and c["revision"]=="R303" and c["policy"]==p
        if match:
            match=(encode(c["rows"])==encode(canonical) if p=="ordered" else Counter(map(encode,c["rows"]))==Counter(map(encode,canonical)))
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
