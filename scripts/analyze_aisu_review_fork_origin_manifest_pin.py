"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
def digest(v): return hashlib.sha256(v).hexdigest()
PIN=b'{"revision": 1, "origins": {"A": "one", "B": "two"}}'
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        manifest=json.dumps({"revision":r["revision"],"origins":r["origins"]}).encode()
        if r["pretty"]: manifest=json.dumps(json.loads(manifest),indent=2).encode()
        (p/"manifest").write_bytes(manifest)
        for label,origin in r["observed"].items():
            (p/label).write_bytes(json.dumps({"label":label,"origin":origin,"payload":"neutral"}).encode())
        with (p/"manifest").open("rb") as f: raw=f.read(257)
        scope=json.loads(raw)["origins"]
        actual={}
        for label in ("A","B"):
            with (p/label).open("rb") as f: row=json.loads(f.read(257))
            actual[row["label"]]=row["origin"]
        pair=scope==actual and len(set(actual.values()))==2
        semantic=json.loads(raw)==json.loads(PIN)
        exact=digest(raw)==digest(PIN)
        return {"caller_pair":pair,"semantic_pin":semantic,"literal_pin":exact,"fixture_match":pair and exact,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_origin_manifest_pin_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
