import json
from pathlib import Path

EXPECTED={"prefix":["s1","s2"],"suffix":["s3"],"boundary":"s2-to-s3"}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_prefix_full_boundary_record_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        agree=c is not None and w is not None and c==w
        complete=agree and c["prefix"]+c["suffix"]==EXPECTED["prefix"]+EXPECTED["suffix"]
        out[r["id"]]=(agree,complete,complete and c==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
