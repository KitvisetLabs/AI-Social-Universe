"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib,tempfile
def raw(v,tag):
    return json.dumps({"revision":v,"tag":tag,"epoch":2}).encode()
def sha(data): return hashlib.sha256(data).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        prior=raw(1,"base")
        successor=raw(2,r["successor"])
        alternate=raw(2,r["alternate"])
        for name,data in {"prior":prior,"successor":successor,"receipt":json.dumps({"previous":sha(prior),"current":sha(successor)}).encode(),"observer":alternate}.items():
            (p/name).write_bytes(data)
        def rd(k):
            with (p/k).open("rb") as f: return f.read(257)
        a,c,u,o=map(rd,("prior","successor","receipt","observer"))
        d=json.loads(u)
        chain=d=={"previous":sha(a),"current":sha(c)}
        same_rev=json.loads(c)["revision"]==json.loads(o)["revision"]==2
        same_bytes=c==o
        expected=sha(o)==sha(raw(2,r["independent_tag"]))
        return {"chain":chain,"same_revision":same_rev,"same_bytes":same_bytes,"observer_pin":expected,"fixture_match":chain and same_rev and same_bytes and expected,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_update_same_revision_fork_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
