import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_mixed_normalization_policy_fixture.json"
def norm(p,x):
    if p=="exact":return x
    if p not in ("NFC","NFKC"):raise ValueError(p)
    return unicodedata.normalize(p,x)
def matches(fields,policy,target):
    transformed=[(norm(policy["keys"],k),norm(policy["values"],v)) for k,v in fields]
    return len({k for k,v in transformed})==len(transformed) and dict(transformed)==target
def analyze(d):
    out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        self_match=matches(c["fields"],c["policy"],d["expected"])
        own_match=matches(c["fields"],d["expected_policy"],d["expected"])
        policy_match=c["policy"]==d["expected_policy"]
        out["self_policy_match"]+=self_match;out["independent_payload_match"]+=own_match;out["exact_policy_match"]+=policy_match
        out["strict_combined"]+=own_match and policy_match
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
