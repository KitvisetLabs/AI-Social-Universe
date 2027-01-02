"""Synthetic independent transform revision and normalized collision multiplicity."""
import json,hashlib,unicodedata
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_transform_revision_collision_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    refs=[c["receipt"] for c in old["cases"] if c["id"] in {"raw-composed","raw-decomposed"}]
    digest=lambda x:hashlib.sha256(x.encode("utf-8")).hexdigest()
    rows=[dict(reference_id=r["reference_id"],raw_digest=digest(r["raw"]),projected_digest=digest(unicodedata.normalize("NFC",r["raw"]))) for r in refs]
    assert all(x["raw_digest"]==r["raw_digest"] for x,r in zip(rows,refs))
    policies={"ordered-exact":"ordered","multiset-exact":"multiset","multiset-permutation":"multiset","ordered-permutation":"ordered","projection-dedup":"multiset","raw-collapse":"multiset","candidate-revision":"ordered","typed-revision":"ordered","transform-swap":"ordered","policy-swap":"ordered","reference-alias":"ordered","extra-field":"ordered"}
    assert f["policies"]==policies
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    decisions={}
    for c in f["cases"]:
        p=policies[c["id"]]; x=c["receipt"]
        match=set(x)=={"transform","transform_revision","batch_policy","rows"} and x["transform"]=="NFC" and x["transform_revision"]=="synthetic-nfc-v1" and x["batch_policy"]==p
        if match:
            match=(encode(x["rows"])==encode(rows) if p=="ordered" else Counter(map(encode,x["rows"]))==Counter(map(encode,rows)))
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,raw_distinct=len({x["raw_digest"] for x in rows}),projected_distinct=len({x["projected_digest"] for x in rows}),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
