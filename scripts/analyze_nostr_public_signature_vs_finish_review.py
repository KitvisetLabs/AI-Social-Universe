"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from research_bip340_reference_verify import BASE,schnorr_verify
from analyze_nostr_eose_progress_composition import cases as page_cases,evaluate as page_check
def evaluate(r):
    vectors=json.loads((BASE/"bip340_public_verification_vectors.json").read_text())["vectors"]
    v=next(x for x in vectors if x["index"]==r["vector"])
    valid=schnorr_verify(bytes.fromhex(v["message_hex"]),bytes.fromhex(v["pubkey_hex"]),bytes.fromhex(v["signature_hex"]))
    page=page_check(next(x for x in page_cases() if x["id"]==r["page"]))
    return [valid,page,False]

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_public_signature_vs_finish_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
