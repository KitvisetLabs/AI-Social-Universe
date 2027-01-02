"""Synthetic finite partial disclosure: identified values vs one common policy."""
from pathlib import Path
from fractions import Fraction
from itertools import product,combinations
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_partial_disclosure_identification_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); models=old["signal_models"]
    den=[p["count"] for p in old["populations"]]
    fixed=[Fraction(v,d) for v,d in zip(old["baseline_observed"][2:],den[2:])]
    q=next(q for q in old["scenarios"] if q["id"]==old["partition_scenario"])
    support=[v for v in product(range(den[0]+1),range(den[1]+1)) if all(x is None or x==v[i] for i,x in enumerate(q["known"])) and (q["total"] is None or sum(v)==q["total"])]
    scores={",".join(map(str,v)):[min([Fraction(min(den[i],v[i]+(action==("first" if i==0 else "second"))),den[i]) for i in range(2)]+fixed) for action in old["actions"]] for v in support}
    universe={}
    for z in f["disclosure_universe"]:
        assert z["id"] not in universe and z["model"] in models and len(z["fees"])==2 and all(type(v) is str for v in z["fees"])
        fees=list(map(Fraction,z["fees"])); assert all(v>=0 for v in fees)
        universe[z["id"]]=(models[z["model"]],fees)
    def solve(ids):
        joint=[universe[k] for k in ids]
        return max(min(scores[key][policy[j]]-fees[j] for cells,fees in joint for j,cell in enumerate(cells) for key in cell) for policy in product(range(len(old["actions"])),repeat=2))
    outcomes={}
    for c in f["disclosure_cases"]:
        n=c["missing"]; known=c["known"]; candidates=c["candidates"]
        if n is None:
            outcomes[c["id"]]={"status":"held-unbounded"}; continue
        ids=known+candidates
        if type(n) is not int or n<0 or n>len(candidates) or len(set(ids))!=len(ids) or not set(ids)<=set(universe) or len(known)+n==0:
            outcomes[c["id"]]={"status":"held-invalid"}; continue
        opts=[known+list(v) for v in combinations(candidates,n)]
        values=[solve(ids) for ids in opts]
        common=solve(sorted({k for ids in opts for k in ids}))
        outcomes[c["id"]]={"status":"synthetic-only","completions":len(opts),"identified":[str(min(values)),str(max(values))],"common_robust":str(common),"min_optima_gap":str(min(values)-common)}
    n=len(outcomes); valid=sum(v["status"]=="synthetic-only" for v in outcomes.values())
    return dict(cases=n,valid_synthetic=valid,held=n-valid,decisions=outcomes)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
