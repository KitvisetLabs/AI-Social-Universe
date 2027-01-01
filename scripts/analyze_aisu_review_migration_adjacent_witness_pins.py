import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_migration_adjacent_witness_pins_fixture.json"
def analyze(d):
    e=d["expected_edges"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        a=c["edges"]
        def eq(keys):return [[z[k] for k in keys] for z in a]==[[z[k] for k in keys] for z in e]
        out["ordered_endpoints"]+=eq(("from","to"))
        out["linked_adjacent"]+=len(a)==2 and a[0]["to"]==a[1]["from"] and a[0]["next"]==a[1]["prev"]
        out["ordered_pins"]+=eq(("prev","next"))
        out["strict_chain"]+=a==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
