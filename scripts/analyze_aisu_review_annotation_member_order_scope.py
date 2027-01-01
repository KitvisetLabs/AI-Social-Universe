import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_annotation_member_order_scope_fixture.json"
def analyze(d):
    e=d["expected"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        a=c["annotations"]
        if type(a) is not list:continue
        out["list"]+=1
        out["string_members"]+=all(type(x) is str for x in a)
        out["loose_sorted_text"]+=sorted(str(x) for x in a)==sorted(e)
        out["exact_order"]+=all(type(x) is str for x in a) and a==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d)
    assert r==d["expected_counts"],r
    print(r)
