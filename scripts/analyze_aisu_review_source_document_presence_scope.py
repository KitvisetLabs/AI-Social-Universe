import json
from pathlib import Path
from tempfile import TemporaryDirectory

EXPECTED={"edge":["a","b"],"source":["x","v1"],"destination":["y","v2"]}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_source_document_presence_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    with TemporaryDirectory() as tmp:
        for r in data["cases"]:
            paths=[Path(tmp)/f'{r["id"]}-{side}' for side in ("source_record","destination_record")]
            for p,side in zip(paths,("source_record","destination_record")):
                if r[side] is not None:
                    p.write_text(r[side],encoding="utf-8")
            agree=r["candidate"]==r["witness"]==EXPECTED
            present=all(p.exists() for p in paths)
            out[r["id"]]=(agree,present,agree and present and [p.read_text(encoding="utf-8") for p in paths]==["x-v1","y-v2"])
    return out

if __name__=="__main__":
    print(analyze(load()))
