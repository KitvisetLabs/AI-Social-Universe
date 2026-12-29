"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib
EXPECTED_SCOPE="fixture-a"
EXPECTED_SHA="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
def evaluate(r):
    if r["scope"]!=EXPECTED_SCOPE or r["finish"] is not True:
        return "hold_scope"
    if [i for i,_ in r["parts"]]!=[0,1,2]:
        return "hold_coverage"
    data=b"".join(bytes.fromhex(x) for _,x in r["parts"])
    return "local_coverage_match_only" if hashlib.sha256(data).hexdigest()==EXPECTED_SHA else "hold_digest"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_scope_manifest_receipt_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
