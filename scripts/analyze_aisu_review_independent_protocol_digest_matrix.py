import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_independent_protocol_digest_matrix_fixture.json"
def analyze(d):
    m={(x["from"],x["to"]):x for x in d["matrix"]};out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        f=c["fields"];pair=(f["from"],f["to"]);loose=pair in m;typed=loose and all(type(x) is int for x in pair)
        exact=typed and all(f[k]==m[pair][k] for k in ("digest","review"))
        out["loose_pair"]+=loose;out["typed_pair"]+=typed;out["typed_pair_digest_review"]+=exact;out["strict_document"]+=exact and f==m[pair]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
