import json
from pathlib import Path

EXPECTED={("old-a","new-a"),("old-b","new-b")}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_translation_route_uniqueness_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for row in data["cases"]:
        c,w=row["candidate"],row["witness"]
        present=c is not None and w is not None
        agree=present and c==w
        cset=set(map(tuple,c or []))
        wset=set(map(tuple,w or []))
        set_agree=present and cset==wset
        one_to_one=present and all(len(x)==len(set(tuple(z) for z in x))==len({z[0] for z in x})==len({z[1] for z in x}) for x in (c,w))
        out[row["id"]]=(agree,set_agree,one_to_one,one_to_one and set_agree and cset==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
