"""Synthetic independently declared uncertainty support completeness."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_independent_interval_support_completeness_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior); models=old["signal_models"]
    expected=next(c["support"] for c in old["coupled_cases"] if c["id"]==f["reference_case"])
    den=[p["count"] for p in old["populations"]]
    fixed=[Fraction(v,d) for v,d in zip(old["baseline_observed"][2:],den[2:])]
    q=next(q for q in old["scenarios"] if q["id"]==old["partition_scenario"])
    support=[v for v in product(range(den[0]+1),range(den[1]+1)) if all(x is None or x==v[i] for i,x in enumerate(q["known"])) and (q["total"] is None or sum(v)==q["total"])]
    scores={",".join(map(str,v)):[min([Fraction(min(den[i],v[i]+(action==("first" if i==0 else "second"))),den[i]) for i in range(2)]+fixed) for action in old["actions"]] for v in support}
    outcomes={}; counts={k:0 for k in f["expected"] if k!="diagnostic_robust"}
    for case in f["cases"]:
        observed=copy.deepcopy(expected)
        if case=="omitted-costly": observed.pop(0)
        if case=="omitted-other": observed.pop()
        if case=="extra-model": observed.append({"model":"first-zero-reversed","intervals":[["0","0"],["0","0"]]})
        if case=="duplicate-model": observed.append(copy.deepcopy(observed[0]))
        if case=="interval-shrunk": observed[0]["intervals"][0]=["0","0"]
        if case=="interval-expanded": observed[0]["intervals"][0]=["0","1/2"]
        if case=="reversed-interval": observed[0]["intervals"][0]=["1/4","0"]
        if case=="boolean-fee": observed[0]["intervals"][0][0]=False
        if case=="reordered": observed.reverse()
        typed=bool(observed) and all(set(z)=={"model","intervals"} and type(z["model"]) is str and type(z["intervals"]) is list and len(z["intervals"])==2 and all(type(x) is list and len(x)==2 and all(type(v) is str for v in x) for x in z["intervals"]) for z in observed)
        valid=False; joint=[]
        if typed:
            try:
                assert len({z["model"] for z in observed})==len(observed)
                for z in observed:
                    assert z["model"] in models
                    intervals=[]
                    for x in z["intervals"]:
                        lo,hi=map(Fraction,x); assert 0<=lo<=hi
                        intervals.append((lo,hi))
                    joint.append((models[z["model"]],intervals))
                valid=True
            except (AssertionError,ValueError,ZeroDivisionError): pass
        if valid:
            robust=max(min(scores[key][policy[j]]-intervals[j][1] for cells,intervals in joint for j,cell in enumerate(cells) for key in cell) for policy in product(range(len(old["actions"])),repeat=2))
            outcomes[case]=str(robust)
        exact=typed and observed==expected
        strict=valid and exact
        for key,val in dict(cases=1,typed=typed,valid_support=valid,exact=exact,strict=strict,held=not strict).items(): counts[key]+=val
    counts["diagnostic_robust"]=outcomes
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
