import json
from pathlib import Path
from tempfile import TemporaryDirectory

EXPECTED={"filename":"context-v1.json","body":{"label":"x","version":1,"scope":"review"}}

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_document_content_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    with TemporaryDirectory() as tmp:
        for r in data["cases"]:
            records=[]
            for side in ("candidate","witness"):
                d=r[side]
                if d is None:
                    records.append(None)
                    continue
                folder=Path(tmp)/r["id"]/side
                folder.mkdir(parents=True)
                # File names are limited to this original two-name synthetic fixture.
                assert d["filename"] in {"context-v1.json","context-v0.json"}
                p=folder/d["filename"]
                p.write_text(json.dumps(d["body"],sort_keys=True),encoding="utf-8")
                records.append({"filename":p.name,"body":json.loads(p.read_text(encoding="utf-8"))})
            agree=records[0] is not None and records[0]==records[1]
            name=agree and records[0]["filename"]==EXPECTED["filename"]
            out[r["id"]]=(agree,name,name and records[0]["body"]==EXPECTED["body"])
    return out

if __name__=="__main__":
    print(analyze(load()))
