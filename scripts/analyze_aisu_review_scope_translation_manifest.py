import json
from pathlib import Path
from tempfile import TemporaryDirectory

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_scope_translation_manifest_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

# Independent documentary reference, not supplied by candidate or witness.
EXPECTED={"from":"w1-v2","to":"w2-v3","old_label":"old-alpha","new_label":"new-beta"}

def analyze(data):
    assert data["expected"] == EXPECTED
    out={}
    with TemporaryDirectory() as tmp:
        for row in data["cases"]:
            paths=[Path(tmp)/f'{row["id"]}-{side}.json' for side in ("candidate","witness")]
            for path,side in zip(paths,("candidate","witness")):
                if row[side] is not None:
                    path.write_text(json.dumps(row[side],sort_keys=True),encoding="utf-8")
            vals=[json.loads(p.read_text(encoding="utf-8")) if p.exists() else None for p in paths]
            agree=all(p.exists() for p in paths) and vals[0]==vals[1]
            out[row["id"]]=(agree,agree and vals[0]==EXPECTED)
    return out

if __name__=="__main__":
    print(analyze(load()))
