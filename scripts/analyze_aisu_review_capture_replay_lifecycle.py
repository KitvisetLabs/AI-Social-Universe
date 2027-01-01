"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    data=enc({"rev":1})
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for k,v in {"capture":data,"receipt":enc({"source":r["source"],"epoch":r["epoch"],"tick":r["tick"],"digest":sha(data)}),"prior":enc({"tick":r["prior"]}),"expected":enc({"prior":1,"next":2,"source":"A","epoch":2})}.items():
            (p/k).write_bytes(v)
        data=(p/"capture").read_bytes()
        obs,prior,pin=(json.loads((p/k).read_bytes()) for k in ("receipt","prior","expected"))
    local=obs["digest"]==sha(data)
    scope=(obs["source"],obs["epoch"])==(pin["source"],pin["epoch"])
    fresh=(prior["tick"],obs["tick"])==(pin["prior"],pin["next"])
    return {"local_digest":local,"scope_match":scope,"time_fresh":fresh,"review_match":local and scope and fresh,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_capture_replay_lifecycle_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
