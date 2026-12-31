import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_policy_version_unknown_fields_fixture.json"
def analyze(d):
    e=d["expected"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        f=c["fields"]
        projected={k:f.get(k,e[k]) for k in e};projected["version"]=int(projected["version"])
        out["loose_projection"]+=projected==e
        keys=set(f)==set(e)
        version=type(f.get("version")) is int and f["version"]==e["version"]
        out["exact_key_set"]+=keys;out["exact_version_integer"]+=version
        out["strict_all"]+=keys and version and f==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
