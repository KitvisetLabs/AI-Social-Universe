"""Offline synthetic documentary comparator, no authority or real consent."""
from pathlib import Path
import copy, hashlib, json
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_independent_pair_table_row_revision_fixture.json").read_text())
    prior=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(prior)).encode()+b"\0"+prior).hexdigest()==f["prior_blob"]
    expected=f["rows"]
    body="fictional documentary payload"
    counts=dict.fromkeys(f["expected"],0)
    for case in f["cases"]:
        rows=copy.deepcopy(expected)
        observed_body=body
        if case=="revision-swapped": rows[0]["revision"],rows[1]["revision"]=rows[1]["revision"],rows[0]["revision"]
        if case=="source-swapped": rows[0]["source"],rows[1]["source"]=rows[1]["source"],rows[0]["source"]
        if case=="id-swapped": rows[0]["id"],rows[1]["id"]=rows[1]["id"],rows[0]["id"]
        if case=="revision-alias": rows[0]["revision"]="REV-A"
        if case=="revision-type": rows[0]["revision"]=True
        if case=="source-type": rows[0]["source"]=1
        if case=="missing-key": del rows[0]["source"]
        if case=="extra-key": rows[0]["alias"]="template-A"
        if case=="body-mutated": observed_body+="!"
        typed=all(set(row)=={"id","encoding","version","source","revision"} and all(type(row[key]) is str for key in ("id","encoding","source","revision")) and type(row["version"]) is int for row in rows)
        identity=typed and [(r["id"],r["encoding"],r["version"]) for r in rows]==[(r["id"],r["encoding"],r["version"]) for r in expected]
        context=identity and rows==expected
        body_exact=observed_body==body
        strict=context and body_exact
        for key,val in dict(cases=1,typed=typed,identity=identity,context_exact=context,body_exact=body_exact,strict=strict,held=not strict).items(): counts[key]+=val
    return counts
if __name__=="__main__":
    print(json.dumps(result(),sort_keys=True))
