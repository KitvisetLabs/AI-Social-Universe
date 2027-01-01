"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from analyze_nostr_scope_manifest_receipt_review import cases as manifests,evaluate as check_manifest
def evaluate(r):
    m=next(x for x in manifests() if x["id"]==r["manifest"])
    if check_manifest(m)!="local_coverage_match_only":
        return "hold_manifest"
    if type(r["observed"]) is not int or not 0<=r["now"]-r["observed"]<=10:
        return "hold_time"
    if r["sequence"] in r["seen"]:
        return "hold_replay"
    return "review_only"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_manifest_freshness_replay_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
