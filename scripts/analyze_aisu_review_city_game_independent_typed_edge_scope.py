import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
PATH=ROOT/"research/architecture/aisu_review_city_game_independent_typed_edge_scope_fixture.json"
def canon(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
def digest(x): return hashlib.sha256(canon(x)).hexdigest()
def load(): return json.loads(PATH.read_text(encoding="utf-8"))
def analyze(f):
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    prior=next(c["receipt"] for c in json.loads(raw)["cases"] if c["id"]=="exact")
    sources=[{"ordinal":j,"scope":e["scope"],"source_digest":prior["source_digests"][j],"endpoint":e["endpoint"],"verified":False} for j,e in enumerate(prior["declaration"]["sources"])]
    d={"schema":"synthetic-typed-edge-scope-v1","scope":{"name":"documentary-only","operative":False,"compatibility":None,"execution":None},"source_scope_digest":prior["digest"],"source_count":len(sources),"sources":sources}
    expected={"declaration":d,"digest":digest(d)}
    decisions={x["id"]:"synthetic-match" if canon(x["receipt"])==canon(expected) else "held" for x in f["cases"]}
    n=len(decisions); matched=sum(v=="synthetic-match" for v in decisions.values())
    result={"cases":n,"matched":matched,"held":n-matched,"compatibility":None,"decisions":decisions}
    return result
if __name__=="__main__":
    f=load(); r=analyze(f)
    assert r==f["expected"]
    print(json.dumps(r,sort_keys=True))
