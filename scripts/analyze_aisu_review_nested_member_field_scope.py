import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_nested_member_field_scope_fixture.json"
def analyze(d):
    e=d["expected"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        a=c["members"]
        if not all(type(x) is dict for x in a):continue
        out["dict_members"]+=1
        proj=[{k:x.get(k) for k in ("label","revision")} for x in a]
        out["loose_projection"]+=proj==e
        keys=all(set(x)=={"label","revision"} for x in a)
        out["exact_keys"]+=keys
        strict=keys and all(type(x["label"]) is str and type(x["revision"]) is int for x in a)
        out["strict_all"]+=strict and a==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected_counts"],r
    print(r)
