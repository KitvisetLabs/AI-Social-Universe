import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_known_protocol_version_gate_fixture.json"
def analyze(d):
    e=d["expected"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        f=c["fields"];projected={k:f.get(k,e[k]) for k in e};projected["version"]=int(projected["version"])
        out["loose_default"]+=projected==e;out["protocol_exact"]+=f.get("protocol")==e["protocol"]
        out["version_exact_int"]+=type(f.get("version")) is int and f["version"]==e["version"]
        out["strict_known_protocol"]+=set(f)==set(e) and all(type(f[k]) is type(v) and f[k]==v for k,v in e.items())
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
