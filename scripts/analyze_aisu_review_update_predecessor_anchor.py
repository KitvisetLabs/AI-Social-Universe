"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib,tempfile
def raw(v):
    return json.dumps({"version":v,"epoch":2}).encode()
def sha(data): return hashlib.sha256(data).hexdigest()
def update(v,previous):
    return json.dumps({"revision":v,"previous":sha(previous),"current":sha(raw(v))}).encode()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        prior=raw(r["prior"])
        current=raw(r["current"])
        receipt=update(r["current"],raw(r["claimed_prior"]))
        (p/"prior").write_bytes(prior)
        (p/"current").write_bytes(current)
        (p/"update").write_bytes(receipt)
        (p/"observer").write_bytes(raw(r["observer"]))
        def bounded(k):
            with (p/k).open("rb") as f: return f.read(257)
        a,c,u,o=map(bounded,("prior","current","update","observer"))
        data=json.loads(u)
        pair=data["current"]==sha(c) and data["previous"]==sha(a)
        external=sha(o)==sha(raw(r["independent_anchor"]))
        prior_pin=a==o
        step=type(data["revision"]) is int and data["revision"]==json.loads(a)["version"]+1
        return {"local_chain":pair,"observer_pin":external,"prior_pin":prior_pin,"next_revision":step,"fixture_match":pair and external and prior_pin and step,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_update_predecessor_anchor_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
