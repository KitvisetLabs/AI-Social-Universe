import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_hash_declaration_schema_exact_fixture.json"
def analyze(d):
    e=dict(d["expected"]);out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        pairs=c["pairs"];m=dict(pairs);loose={k.casefold():v for k,v in pairs}
        projected={k:loose.get(k,e[k]) for k in e};projected["algorithm"]=projected["algorithm"].casefold();projected["version"]=int(projected["version"])
        keys=[k for k,v in pairs];exact_keys=len(keys)==len(set(keys)) and set(keys)==set(e)
        values=all(k in m and type(m[k]) is type(v) and m[k]==v for k,v in e.items())
        out["loose_default_projection"]+=projected==e;out["unique_exact_keys"]+=exact_keys;out["exact_required_values"]+=values
        out["strict_map"]+=exact_keys and values;out["strict_order"]+=pairs==d["expected"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
