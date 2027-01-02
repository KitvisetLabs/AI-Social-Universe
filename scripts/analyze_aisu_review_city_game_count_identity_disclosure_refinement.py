"""Synthetic partial disclosure: count interval versus identity refinement."""
from pathlib import Path
from fractions import Fraction
from itertools import product,combinations
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_count_identity_disclosure_refinement_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); models=old["signal_models"]
    den=[p["count"] for p in old["populations"]]
    fixed=[Fraction(v,d) for v,d in zip(old["baseline_observed"][2:],den[2:])]
    q=next(q for q in old["scenarios"] if q["id"]==old["partition_scenario"])
    support=[v for v in product(range(den[0]+1),range(den[1]+1)) if all(x is None or x==v[i] for i,x in enumerate(q["known"])) and (q["total"] is None or sum(v)==q["total"])]
    scores={",".join(map(str,v)):[min([Fraction(min(den[i],v[i]+(action==("first" if i==0 else "second"))),den[i]) for i in range(2)]+fixed) for action in old["actions"]] for v in support}
    universe={z["id"]:(models[z["model"]],list(map(Fraction,z["fees"]))) for z in old["disclosure_universe"]}
    def solve(ids):
        joint=[universe[k] for k in ids]
        return max(min(scores[key][policy[j]]-fees[j] for cells,fees in joint for j,cell in enumerate(cells) for key in cell) for policy in product(range(len(old["actions"])),repeat=2))
    outcomes={}
    for c in f["refinement_cases"]:
        known=c["known"]; candidates=c["candidates"]; req=set(c["required"]); exc=set(c["excluded"]); r=c["range"]
        valid=len(r)==2 and all(type(v) is int for v in r) and 0<=r[0]<=r[1]<=len(candidates) and len(set(known+candidates))==len(known+candidates) and set(known+candidates)<=set(universe) and req<=set(candidates) and exc<=set(candidates) and not req&exc
        if not valid:
            outcomes[c["id"]]={"status":"held-invalid"}; continue
        opts=[known+list(v) for n in range(r[0],r[1]+1) for v in combinations(candidates,n) if req<=set(v) and not exc&set(v) and known+list(v)]
        if not opts:
            outcomes[c["id"]]={"status":"held-empty"}; continue
        values=[solve(ids) for ids in opts]
        common=solve(sorted({k for ids in opts for k in ids}))
        outcomes[c["id"]]={"status":"synthetic-only","completions":len(opts),"identified":[str(min(values)),str(max(values))],"common_robust":str(common),"min_optima_gap":str(min(values)-common)}
    n=len(outcomes); valid=sum(v["status"]=="synthetic-only" for v in outcomes.values())
    return dict(cases=n,valid_synthetic=valid,held=n-valid,decisions=outcomes)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
