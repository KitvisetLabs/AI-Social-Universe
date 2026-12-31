import json
from pathlib import Path
from tempfile import TemporaryDirectory

EXPECTED=b'{"label":"x","version":1}'

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_raw_json_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def strict(pairs):
    d={}
    for k,v in pairs:
        if k in d:
            raise ValueError("duplicate key")
        d[k]=v
    return d

def analyze(data):
    out={}
    with TemporaryDirectory() as tmp:
        for row in data["cases"]:
            paths=[Path(tmp)/f'{row["id"]}-{side}.json' for side in ("candidate","witness")]
            for p,side in zip(paths,("candidate","witness")):
                p.write_bytes(row[side].encode("utf-8"))
            c,w=[p.read_bytes() for p in paths]
            raw_agree=c==w
            loose=json.loads(c)==json.loads(w)==json.loads(EXPECTED)
            try:
                semantic=json.loads(c,object_pairs_hook=strict)==json.loads(w,object_pairs_hook=strict)==json.loads(EXPECTED)
            except ValueError:
                semantic=False
            out[row["id"]]=(raw_agree,loose,semantic,semantic and c==w==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
