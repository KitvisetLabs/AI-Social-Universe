import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
PATH=ROOT/"research/architecture/aisu_review_city_game_independent_typed_scope_frame_boundary_fixture.json"
def canon(x): return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
def sha(x): return hashlib.sha256(x).hexdigest()
def load(): return json.loads(PATH.read_text(encoding="utf-8"))
def analyze(f):
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    prior=next(c["receipt"] for c in json.loads(raw)["cases"] if c["id"]=="exact")
    body=prior["raw"].encode("utf-8")
    header=f"TYPED-SCOPE/1:{len(body)}:".encode("ascii")
    frame=header+body
    d={"schema":"synthetic-typed-scope-frame-v1","encoding":"utf-8","length_unit":"octets","header_length":len(header),"body_offset":len(header),"body_length":len(body),"frame_length":len(frame),"body_digest":sha(body),"frame_digest":sha(frame),"source_declaration_digest":sha(canon(prior["declaration"]))}
    expected={"declaration":d,"frame":frame.decode("utf-8")}
    decisions={x["id"]:"synthetic-match" if canon(x["receipt"])==canon(expected) else "held" for x in f["cases"]}
    n=len(decisions); matched=sum(v=="synthetic-match" for v in decisions.values())
    result={"cases":n,"matched":matched,"held":n-matched,"compatibility":None,"decisions":decisions}
    return result
if __name__=="__main__":
    f=load(); r=analyze(f)
    assert r==f["expected"]
    print(json.dumps(r,sort_keys=True))
