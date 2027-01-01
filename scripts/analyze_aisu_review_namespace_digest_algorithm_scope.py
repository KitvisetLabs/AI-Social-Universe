import json,hashlib,copy
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_namespace_digest_algorithm_scope_fixture.json"
def encode(v):return json.dumps(v,separators=(",",":"),ensure_ascii=False).encode()
def analyze(d,raw):
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==d["source_git_blob"]
    e=json.loads(raw)["expected"];pin=hashlib.sha256(encode(e)).hexdigest();out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        v=copy.deepcopy(e);t=c["change"];rev=d["source_revision"]
        if t=="reverse":v.reverse()
        elif t=="dict":v=dict(v)
        elif t=="mapping":v[2][1]="S2"
        elif t=="revision":rev="old"
        actual=hashlib.new(c["algorithm"].lower(),encode(v)).hexdigest();claim=actual
        alg=c["algorithm"]==d["expected_policy"]["algorithm"];revision=rev==d["source_revision"]
        out["self_digest"]+=claim==actual;out["algorithm_exact"]+=alg;out["source_revision_exact"]+=revision;out["independent_digest"]+=actual==pin
        out["strict"]+=alg and revision and v==e and claim==actual==pin
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes();r=analyze(d,raw);assert r==d["expected_counts"],r
    print(r)
