import json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_digest_witness_fixture.json"
def gitblob(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
def analyze(d,raw):
    pin=d["expected_git_blob"]
    assert gitblob(raw)==pin
    result={k:0 for k in d["expected"]}
    for c in d["cases"]:
        tr=c["transform"]
        if tr=="none": new=raw
        elif tr=="append": new=raw+b"\n"
        else:
            v=json.loads(raw)
            if tr=="reverse_cases":v["cases"].reverse()
            elif tr=="change_scope":v["scope"]="changed synthetic scope"
            elif tr!="minify":raise ValueError(tr)
            new=json.dumps(v,ensure_ascii=False,separators=(",",":")).encode("utf-8")
        digest=gitblob(new)
        claim=digest if c["claim"]=="self" else pin
        result["self_claim_match"]+=claim==digest
        result["declared_pin_match"]+=claim==pin
        result["actual_pin_match"]+=digest==pin
        result["combined_gate"]+=claim==digest==pin
    return result
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    raw=(Path(__file__).resolve().parents[1]/d["source_path"]).read_bytes()
    r=analyze(d,raw);assert r==d["expected"],r
    print(r)
