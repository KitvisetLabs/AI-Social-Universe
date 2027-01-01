import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_migration_edge_context_binding_fixture.json"
def analyze(d):
    e=d["expected_edges"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        a=c["edges"]
        def equal(keys):return [[x[k] for k in keys] for x in a]==[[x[k] for k in keys] for x in e]
        out["ordered_endpoints"]+=equal(("from","to"))
        out["ordered_context"]+=equal(("doc","source_revision"))
        out["ordered_review"]+=equal(("review",))
        out["strict_chain"]+=a==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
