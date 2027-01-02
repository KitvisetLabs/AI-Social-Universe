"""Synthetic interval uncertainty with model/fee coupling vs rectangular relaxation."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_coupled_signal_fee_interval_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); models=old["signal_models"]
    den=[p["count"] for p in old["populations"]]
    fixed=[Fraction(v,d) for v,d in zip(old["baseline_observed"][2:],den[2:])]
    q=next(q for q in old["scenarios"] if q["id"]==old["partition_scenario"])
    support=[v for v in product(range(den[0]+1),range(den[1]+1)) if all(x is None or x==v[i] for i,x in enumerate(q["known"])) and (q["total"] is None or sum(v)==q["total"])]
    scores={",".join(map(str,v)):[min([Fraction(min(den[i],v[i]+(action==("first" if i==0 else "second"))),den[i]) for i in range(2)]+fixed) for action in old["actions"]] for v in support}
    static=max(min(v[j] for v in scores.values()) for j in range(len(old["actions"])))
    outcomes={}
    for c in f["coupled_cases"]:
        joint=[]
        try:
            assert c["support"]
            for z in c["support"]:
                assert z["model"] in models and len(z["intervals"])==2
                intervals=[]
                for x in z["intervals"]:
                    assert type(x) is list and len(x)==2 and all(type(v) is str for v in x)
                    lo,hi=map(Fraction,x); assert 0<=lo<=hi
                    intervals.append((lo,hi))
                joint.append((models[z["model"]],intervals))
        except (AssertionError,ValueError,ZeroDivisionError,TypeError,KeyError):
            outcomes[c["id"]]={"status":"held-invalid"}; continue
        maxfees=[max(intervals[j][1] for _,intervals in joint) for j in range(2)]
        def solve(rectangle, endpoint):
            return max(min(scores[key][policy[j]]-(maxfees[j] if rectangle else intervals[j][endpoint]) for cells,intervals in joint for j,cell in enumerate(cells) for key in cell) for policy in product(range(len(old["actions"])),repeat=2))
        low=solve(False,1); upper=solve(False,0); rectangle=solve(True,1)
        outcomes[c["id"]]={"status":"synthetic-only","coupled_robust":str(low),"coupled_lowerfee_bound":str(upper),"rectangular_robust":str(rectangle),"coupling_gap":str(low-rectangle),"optional_best":str(max(static,low))}
    n=len(outcomes); valid=sum(v["status"]=="synthetic-only" for v in outcomes.values())
    return dict(cases=n,valid_synthetic=valid,held=n-valid,decisions=outcomes)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
