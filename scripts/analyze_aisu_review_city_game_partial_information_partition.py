"""Synthetic partial-information partition: robust common actions by cell."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_partial_information_partition_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    den=[p["count"] for p in old["populations"]]
    fixed=[Fraction(v,d) for v,d in zip(old["baseline_observed"][2:],den[2:])]
    q=next(q for q in old["scenarios"] if q["id"]==f["partition_scenario"])
    support=[v for v in product(range(den[0]+1),range(den[1]+1)) if all(x is None or x==v[i] for i,x in enumerate(q["known"])) and (q["total"] is None or sum(v)==q["total"])]
    scores={",".join(map(str,v)):[min([Fraction(min(den[i],v[i]+(action==("first" if i==0 else "second"))),den[i]) for i in range(2)]+fixed) for action in old["actions"]] for v in support}
    def cell_value(c): return max(min(scores[k][j] for k in c) for j in range(len(old["actions"])))
    static=cell_value(list(scores))
    full=min(max(v) for v in scores.values())
    results={}
    for c in f["partition_cases"]:
        cells=c["cells"]
        flat=[k for cell in cells for k in cell]
        if not all(cells) or len(flat)!=len(scores) or set(flat)!=set(scores):
            results[c["id"]]={"status":"held-invalid-partition"}; continue
        values=[cell_value(cell) for cell in cells]
        results[c["id"]]={"status":"synthetic-only","cells":len(cells),"cell_robust":list(map(str,values)),"partition_robust":str(min(values)),"static_robust":str(static),"full_information_upper":str(full)}
    n=len(results); valid=sum(v["status"]=="synthetic-only" for v in results.values())
    return dict(cases=n,valid_synthetic=valid,held=n-valid,partitions=results)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
