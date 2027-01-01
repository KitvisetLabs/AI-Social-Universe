"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_lm_aisu_aggregate_status_boundary import cases as ledger_cases,evaluate as ledger_check
from analyze_nostr_protected_auth_composition import cases as publication_cases,evaluate as publication_check
def evaluate(r):
    a=next(x for x in ledger_cases() if x["id"]==r["ledger"])
    b=next(x for x in publication_cases() if x["id"]==r["publication"])
    state="review_only_no_authority" if ledger_check(a)=="local_shape_only" and publication_check(b)=="review_only" else "hold_no_authority"
    return state
def authority_flags():
    return {"identity_verified":False,"real_transfer":False,"retry_authorized":False,"publication_authorized":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/lm_aisu_no_authority_composition_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
    assert not any(authority_flags().values())
