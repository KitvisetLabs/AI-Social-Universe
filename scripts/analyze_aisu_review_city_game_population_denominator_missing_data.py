"""Synthetic missing-data population bounds; not forecast."""
from pathlib import Path
from fractions import Fraction
import copy,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_population_denominator_missing_data_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    old=json.loads(prior)
    expected=[dict(population=p["population"],denominator=p["count"],observed=v) for p,v in zip(old["populations"],f["baseline_observed"])]
    counts={k:0 for k in f["expected"] if k!="bounds"}; bounds={}
    for case in f["cases"]:
        rows=copy.deepcopy(expected)
        body=b"fictional document"
        observed_body=body
        if case=="missing-first": rows[0]["observed"]=None
        if case=="missing-all":
            for r in rows: r["observed"]=None
        if case=="missing-key": del rows[0]["observed"]
        if case=="boolean-alias": rows[0]["observed"]=True
        if case=="negative-count": rows[0]["observed"]=-1
        if case=="exceeds-denominator": rows[0]["observed"]=rows[0]["denominator"]+1
        if case=="extra-group": rows.append(dict(population="extra",denominator=1,observed=1))
        if case=="denominator-swapped": rows[0]["denominator"],rows[1]["denominator"]=rows[1]["denominator"],rows[0]["denominator"]
        if case=="body-mutated": observed_body+=b"!"
        typed=len(rows)==len(expected) and all(set(r)=={"population","denominator","observed"} and type(r["population"]) is str and type(r["denominator"]) is int and (r["observed"] is None or type(r["observed"]) is int) for r in rows)
        validity=typed and all(r["denominator"]>0 and (r["observed"] is None or 0<=r["observed"]<=r["denominator"]) for r in rows)
        denominator_exact=typed and [(r["population"],r["denominator"]) for r in rows]==[(r["population"],r["denominator"]) for r in expected]
        complete=typed and all(r["observed"] is not None for r in rows)
        if validity:
            denom=sum(r["denominator"] for r in rows)
            known=sum(r["observed"] for r in rows if r["observed"] is not None)
            missing=sum(r["denominator"] for r in rows if r["observed"] is None)
            bounds[case]=[str(Fraction(known,denom)),str(Fraction(known+missing,denom))]
        strict=validity and denominator_exact and complete and observed_body==body and rows==expected
        for key,val in dict(cases=1,typed=typed,valid_bounds=validity,denominator_exact=denominator_exact,complete=complete,strict=strict,held=not strict).items(): counts[key]+=val
    counts["bounds"]=bounds
    return counts
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
