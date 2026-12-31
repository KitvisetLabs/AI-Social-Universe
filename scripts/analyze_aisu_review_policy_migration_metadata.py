import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_policy_migration_metadata_fixture.json"
def analyze(d):
    e=d["expected"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        f=c["fields"]
        out["loose_increment"]+=int(f["to_version"])-int(f["from_version"])==1
        ends=all(type(f[k]) is int and f[k]==e[k] for k in ("from_version","to_version"))
        out["exact_endpoints"]+=ends
        out["review_ref_match"]+=f.get("review_ref")==e["review_ref"]
        out["strict_metadata"]+=ends and f==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
