"""Synthetic common signal policy under ambiguous partition models and cost."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_partition_cost_uncertain_signal_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    models={c["id"]:c["cells"] for c in old["partition_cases"] if c["id"] in ("first-zero","first-full","middle-isolated")}
    models["first-zero-reversed"]=models["first-zero"][::-1]
    assert models==f["signal_models"]
    den=[p["count"] for p in old["populations"]]
    fixed=[Fraction(v,d) for v,d in zip(old["baseline_observed"][2:],den[2:])]
    q=next(q for q in old["scenarios"] if q["id"]==old["partition_scenario"])
    support=[v for v in product(range(den[0]+1),range(den[1]+1)) if all(x is None or x==v[i] for i,x in enumerate(q["known"])) and (q["total"] is None or sum(v)==q["total"])]
    scores={",".join(map(str,v)):[min([Fraction(min(den[i],v[i]+(action==("first" if i==0 else "second"))),den[i]) for i in range(2)]+fixed) for action in old["actions"]] for v in support}
    static=max(min(v[j] for v in scores.values()) for j in range(len(old["actions"])))
    outcomes={}
    for c in f["fee_cases"]:
        fee=c["fee"]
        if type(fee) is not str or not c["models"] or not all(k in models for k in c["models"]):
            outcomes[c["id"]]={"status":"held-invalid"}; continue
        try: fee=Fraction(fee)
        except (ValueError,ZeroDivisionError):
            outcomes[c["id"]]={"status":"held-invalid"}; continue
        if fee<0:
            outcomes[c["id"]]={"status":"held-invalid"}; continue
        vals=[]
        for policy in product(range(len(old["actions"])),repeat=2):
            vals.append(min(scores[key][policy[j]] for name in c["models"] for j,cell in enumerate(models[name]) for key in cell))
        best=max(vals); net=best-fee
        outcomes[c["id"]]={"status":"synthetic-only","robust":str(best),"net":str(net),"optional_best":str(max(static,net)),"decision":"informative" if net>static else "tie" if net==static else "none","policies":vals.count(best)}
    n=len(outcomes); valid=sum(v["status"]=="synthetic-only" for v in outcomes.values())
    return dict(cases=n,valid_synthetic=valid,held=n-valid,decisions=outcomes)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
