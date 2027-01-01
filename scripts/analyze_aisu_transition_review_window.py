"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile, hashlib
def enc(x): return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x): return hashlib.sha256(x).hexdigest()
def evaluate(r):
    old=enc({"producer":"A","revision":1})
    new=enc({"producer":"B","revision":2})
    review=enc({"prior":sha(old),"candidate":sha(new),"start":22,"expiry":r["expiry"],"reviewer":r["reviewer"]})
    pinned=enc({"prior":sha(old),"candidate":sha(new),"start":22,"expiry":24,"reviewer":"A"})
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for key, raw in {"old":old,"new":new,"review":review,"clock":enc({"tick":r["tick"]})}.items():
            (p/key).write_bytes(raw)
        old,new,review,clock=((p/key).read_bytes() for key in ("old","new","review","clock"))
    d=json.loads(review)
    tick=json.loads(clock)["tick"]
    pair=d["prior"]==sha(old) and d["candidate"]==sha(new)
    pin=review==pinned
    fresh=d["start"]<=tick<=d["expiry"]
    return {"pair":pair,"review_pin":pin,"fresh":fresh,"independent_match":pair and pin and fresh,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_transition_review_window_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
