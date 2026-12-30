"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib
OLD=b'{"revision":1,"origins":{"A":"one","B":"two"}}'
NEW=b'{"revision":2,"origins":{"A":"one","B":"three"}}'
def sha(x):return hashlib.sha256(x).hexdigest()
def evaluate(r):
    with tempfile.TemporaryDirectory() as t:
        p=Path(t)
        old=OLD if r["prior"]=="old" else NEW
        new=NEW if r["candidate"]=="new" else OLD
        receipt=json.dumps({"prior":sha(old),"candidate":sha(new),"changed":r["changed"]}).encode()
        for k,v in {"prior":old,"candidate":new,"receipt":receipt}.items():(p/k).write_bytes(v)
        def read(k):
            with (p/k).open("rb") as f:return f.read(257)
        a,c,u=map(read,("prior","candidate","receipt"))
        rec=json.loads(u)
        ao=json.loads(a)["origins"];co=json.loads(c)["origins"]
        delta=sorted(k for k in set(ao)|set(co) if ao.get(k)!=co.get(k))
        pair=rec["prior"]==sha(a) and rec["candidate"]==sha(c)
        declared=delta==rec["changed"]
        transition=a==OLD and c==NEW and delta==["B"]
        return {"pair":pair,"declared_delta":declared,"pinned_transition":transition,"fixture_match":pair and declared and transition,"authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_fork_origin_transition_delta_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
