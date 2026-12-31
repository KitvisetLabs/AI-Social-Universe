import json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_migration_chain_exact_edges_fixture.json"
def analyze(d):
    e=d["expected_edges"];out={k:0 for k in d["expected_counts"]}
    for c in d["cases"]:
        edges=c["edges"];reach={1}
        for _ in range(len(edges)):
            reach|={y for x,y,r in edges if x in reach}
        typed=all(type(x) is int and type(y) is int and type(r) is str for x,y,r in edges)
        out["loose_reachable"]+=3 in reach
        out["strict_endpoint_order"]+=typed and [z[:2] for z in edges]==[z[:2] for z in e]
        out["typed_edge_set_match"]+=typed and {tuple(z) for z in edges}=={tuple(z) for z in e}
        out["strict_chain"]+=typed and edges==e
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
