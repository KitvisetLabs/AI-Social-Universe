"""Synthetic robust static decision vs completion-informed upper bound."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_robust_common_decision_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    den=[p["count"] for p in old["populations"]]
    fixed=[Fraction(v,d) for v,d in zip(old["baseline_observed"][2:],den[2:])]
    decisions={}
    for q in f["scenarios"]:
        total=q["total"]; known=q["known"]
        if total is not None and type(total) is not int or len(known)!=2 or any(x is not None and type(x) is not int for x in known):
            decisions[q["id"]]={"status":"held-invalid","support":0}; continue
        support=[v for v in product(range(den[0]+1),range(den[1]+1)) if all(x is None or x==v[i] for i,x in enumerate(known)) and (total is None or sum(v)==total)]
        if not support:
            decisions[q["id"]]={"status":"held-empty","support":0}; continue
        scores=[[min([Fraction(min(den[i],v[i]+(action==("first" if i==0 else "second"))),den[i]) for i in range(2)]+fixed) for action in f["actions"]] for v in support]
        worst=[min(row[j] for row in scores) for j in range(len(f["actions"]))]
        robust=max(worst); adaptive=min(max(row) for row in scores)
        decisions[q["id"]]={"status":"synthetic-only","support":len(support),"static_scores":list(map(str,worst)),"robust":str(robust),"adaptive_upper":str(adaptive),"gap":str(adaptive-robust)}
    n=len(decisions); valid=sum(d["status"]=="synthetic-only" for d in decisions.values())
    return dict(scenario_count=n,valid_synthetic=valid,held=n-valid,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
