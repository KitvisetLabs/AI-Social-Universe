import hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
PATH=ROOT/"research/architecture/aisu_review_city_game_independent_edge_context_chain_fixture.json"
def canon(x):
    return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode("utf-8")
def digest(x):
    return hashlib.sha256(canon(x)).hexdigest()
def load():
    return json.loads(PATH.read_text(encoding="utf-8"))
def analyze(f):
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    prior=next(c["receipt"] for c in json.loads(raw)["cases"] if c["id"]=="exact")
    contexts=[{"ordinal":j,"from":e["edge"]["from"],"to":e["edge"]["to"],"source":e["edge"]["source"],"edge_witness":e["witness"],"predecessor":e["predecessor_witness"],"context_scope":f"edge-{j}-documentary-only"} for j,e in enumerate(prior["chain"]["edges"])]
    d={"schema":"synthetic-edge-context-chain-v1","algorithm":"sha256","encoding":"sorted-json-utf8","prior_chain_digest":prior["digest"],"contexts":contexts}
    e={"declaration":d,"context_digests":[digest(x) for x in contexts]}
    expected={"envelope":e,"digest":digest(e)}
    decisions={x["id"]:"synthetic-match" if canon(x["receipt"])==canon(expected) else "held" for x in f["cases"]}
    n=len(decisions)
    matched=sum(v=="synthetic-match" for v in decisions.values())
    result={"cases":n,"matched":matched,"held":n-matched,"compatibility":None,"decisions":decisions}
    return result
if __name__=="__main__":
    f=load()
    r=analyze(f)
    assert r==f["expected"]
    print(json.dumps(r,sort_keys=True))
