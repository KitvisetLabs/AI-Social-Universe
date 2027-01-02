"""Synthetic independent case-to-receipt binding; no authority."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_receipt_identity_binding_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    prior=json.loads(raw)
    refs={x["id"]:x for x in prior["receipt_cases"] if prior["expected"]["decisions"][x["id"]]["status"]=="synthetic-only"}
    enc=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    bindings={"count-one":"count-one","count-range":"count-range","identity-required":"identity-required","identity-excluded":"identity-excluded","known-plus-range":"known-plus-range","known-exclude-adverse":"known-exclude-adverse","unknown-case":"count-one","paired-relabel":"count-one","scope-swap":"count-one","typed-case":"count-one","null-reference":"count-one","revision-rewrite":"count-one"}
    assert f["test_case_bindings"]==bindings
    outcomes={}
    for c in f["receipt_cases"]:
        expected=refs.get(bindings.get(c["id"]))
        if expected is None or type(c["case_scope"]) is not str or c["case_scope"]!=expected["id"] or enc(c["reference_id"])!=enc(expected["reference_id"]) or enc(c["receipt"])!=enc(expected["receipt"]):
            outcomes[c["id"]]={"status":"held-binding"}
        else:
            outcomes[c["id"]]=prior["expected"]["decisions"][expected["id"]]
    n=len(outcomes); valid=sum(x["status"]=="synthetic-only" for x in outcomes.values())
    return dict(cases=n,valid_synthetic=valid,held=n-valid,decisions=outcomes)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
