import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_context_type_alias_scope_fixture.json"
def analyze(d):
    e=d["expected_context"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        loose=(unicodedata.normalize("NFKC",str(c["document"]))==e["document"] and int(c["revision"])==e["revision"] and c["purpose"].casefold()==e["purpose"])
        flags=[type(c[k]) is type(e[k]) and c[k]==e[k] for k in ("document","revision","purpose")]
        out["loose_all"]+=loose
        for k,v in zip(("strict_document","strict_revision","strict_purpose"),flags):out[k]+=v
        out["strict_all"]+=all(flags)
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r=analyze(d);assert r==d["expected_counts"],r
    print(r)
