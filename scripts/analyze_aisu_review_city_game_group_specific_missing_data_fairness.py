"""Synthetic group-specific missing-data bounds, no real people or forecast."""
from pathlib import Path
from fractions import Fraction
from itertools import product
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def summarize(rows):
    supports=[range(r["denominator"]+1) if r["observed"] is None else [r["observed"]] for r in rows]
    values=[]
    for v in product(*supports):
        rates=[Fraction(k,r["denominator"]) for k,r in zip(v,rows)]
        values.append((Fraction(sum(v),sum(r["denominator"] for r in rows)),sum(rates)/len(rates),max(rates)-min(rates),min(rates)))
    out={"completions":len(values)}
    for i,k in enumerate(("pooled","group_equal","gap","minimum")):
        out[k]=[str(min(v[i] for v in values)),str(max(v[i] for v in values))]
    return out
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_group_specific_missing_data_fairness_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    expected=[dict(population=p["population"],denominator=p["count"],observed=v) for p,v in zip(old["populations"],old["baseline_observed"])]
    counts={k:0 for k in f["expected"] if k!="summaries"}; summaries={}
    for case in f["cases"]:
        rows=copy.deepcopy(expected)
        body=b"fictional document"
        observed_body=body
        if case=="missing-first": rows[0]["observed"]=None
        if case=="missing-second": rows[1]["observed"]=None
        if case=="missing-all":
            for r in rows: r["observed"]=None
        if case=="known-zero-first": rows[0]["observed"]=0
        if case=="denominator-swapped": rows[0]["denominator"],rows[1]["denominator"]=rows[1]["denominator"],rows[0]["denominator"]
        if case=="bad-bool": rows[0]["observed"]=True
        if case=="body-mutated": observed_body+=b"!"
        if case=="negative": rows[0]["observed"]=-1
        if case=="missing-key": del rows[0]["observed"]
        typed=len(rows)==len(expected) and all(set(r)=={"population","denominator","observed"} and type(r["population"]) is str and type(r["denominator"]) is int and (r["observed"] is None or type(r["observed"]) is int) for r in rows)
        validity=typed and all(r["denominator"]>0 and (r["observed"] is None or 0<=r["observed"]<=r["denominator"]) for r in rows)
        denominator_exact=typed and [(r["population"],r["denominator"]) for r in rows]==[(r["population"],r["denominator"]) for r in expected]
        if validity: summaries[case]=summarize(rows)
        strict=validity and denominator_exact and observed_body==body and rows==expected
        for key,val in dict(cases=1,typed=typed,valid_bounds=validity,denominator_exact=denominator_exact,strict=strict,held=not strict).items(): counts[key]+=val
    counts["summaries"]=summaries
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
