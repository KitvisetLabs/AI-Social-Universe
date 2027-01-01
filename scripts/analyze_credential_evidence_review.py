"""AISU R31 synthetic evidence-marker preflight only, no VC processing or authorization."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/credential_evidence_review.json"
def classify(markers,obs):
    if set(markers)!=set(obs) or any(obs[x] is not True for x in markers): return "hold"
    return "research_markers_only_not_authorization"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); base=dict.fromkeys(d["markers"],True); assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=classify(d["markers"],base|c["changes"]); assert result==c["expected"]; print(c["id"],result)
