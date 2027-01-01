"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def sha(x):return hashlib.sha256(x).hexdigest()
def receipt(source,raw):return enc({"source":source,"context":"toy","tick":1,"digest":sha(raw)})
def evaluate(r):
    raw=enc({"rev":1})
    pinned=receipt("toy-A",raw)
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        for k,v in {"capture":raw,"prior":receipt(r["prior"],raw),"candidate":receipt(r["candidate"],raw),"expect":receipt(r["expected"],raw)}.items():
            (p/k).write_bytes(v)
        raw,prior,candidate,expected=((p/k).read_bytes() for k in ("capture","prior","candidate","expect"))
    local=json.loads(candidate)["digest"]==sha(raw)
    caller=candidate==expected
    retained=candidate==pinned
    prior_ok=prior==pinned
    return {"local_pair":local,"caller_pin":caller,"retained_pin":retained,"previous_source":prior_ok,"neutral_review":local and caller and retained and prior_ok,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_capture_source_coreplacement_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
