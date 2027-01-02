import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
PATH=ROOT/"research/architecture/aisu_review_city_game_independent_parser_length_limit_fixture.json"
def canon(x): return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
def sha(x): return hashlib.sha256(x).hexdigest()
def load(): return json.loads(PATH.read_text(encoding="utf-8"))
def parse(frame):
    b=frame.encode("utf-8")
    m=re.match(rb"TYPED-SCOPE/1:(0|[1-9][0-9]{0,2}):",b)
    if m is None: return None
    length=int(m.group(1))
    if length>680 or len(b)-m.end()!=length: return None
    return length
def analyze(f):
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    prior=next(c["receipt"] for c in json.loads(raw)["cases"] if c["id"]=="exact")
    frame=prior["frame"]; length=parse(frame)
    d={"schema":"synthetic-bounded-frame-parser-v1","encoding":"utf-8","prefix":"TYPED-SCOPE/1:","maximum_body_octets":680,"maximum_length_digits":3,"expected_body_octets":length,"expected_frame_digest":sha(frame.encode("utf-8")),"source_parser_digest":sha(canon(prior["declaration"])),"allow_trailing":False}
    expected={"declaration":d,"frame":frame}
    decisions={x["id"]:"synthetic-match" if parse(x["receipt"]["frame"])==length and canon(x["receipt"])==canon(expected) else "held" for x in f["cases"]}
    n=len(decisions); matched=sum(v=="synthetic-match" for v in decisions.values())
    result={"cases":n,"matched":matched,"held":n-matched,"compatibility":None,"decisions":decisions}
    return result
if __name__=="__main__":
    f=load(); r=analyze(f)
    assert r==f["expected"]
    print(json.dumps(r,sort_keys=True))
