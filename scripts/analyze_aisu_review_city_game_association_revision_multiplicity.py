"""Synthetic independent association revision and batch multiplicity."""
import json, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_association_revision_multiplicity_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    expected=[dict(case_id=c["id"],reference_id=old["test_case_bindings"][c["id"]]) for c in old["receipt_cases"] if old["expected"]["decisions"][c["id"]]["status"]=="synthetic-only"]
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"))
    decisions={}
    for c in f["cases"]:
        match=set(c)=={"id","revision","rows"} and type(c["revision"]) is str and c["revision"]=="R302" and encode(c["rows"])==encode(expected)
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
