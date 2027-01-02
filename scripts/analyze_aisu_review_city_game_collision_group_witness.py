"""Synthetic independent collision group witness and transform scope."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_collision_group_witness_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    p=next(c["receipt"] for c in old["cases"] if c["id"]=="ordered-exact")
    rows=p["rows"]
    assert len({x["projected_digest"] for x in rows})==1 and len({x["raw_digest"] for x in rows})==2
    group=dict(scope="synthetic-collision-group",source_revision="R309",transform=p["transform"],transform_revision=p["transform_revision"],members=rows,projected_digest=rows[0]["projected_digest"])
    encode=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
    witness=hashlib.sha256(encode(group)).hexdigest()
    decisions={}
    for c in f["cases"]:
        actual=c["receipt"]
        match=set(actual)=={"group","witness"} and encode(actual["group"])==encode(group) and actual["witness"]==witness and hashlib.sha256(encode(actual["group"])).hexdigest()==witness
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,group_member_count=len(rows),projected_distinct=len({x["projected_digest"] for x in rows}),decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
