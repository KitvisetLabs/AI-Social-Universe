"""Original synthetic review-only witness lifecycle fixture."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()

def evaluate(row):
    candidate = {k: row[k] for k in ("prior", "current")}
    witness = {"prior": row["witness_prior"], "current": row["witness_current"]}
    # Separate fixed expected pair: toy assumption, not a real signed registry.
    fixed = {"prior": {"revision":2,"source":"A","receipt_id":"r2"},
             "current":{"revision":3,"source":"B","receipt_id":"r3"}}
    with TemporaryDirectory() as d:
        p = Path(d)
        for name, obj in (("candidate", candidate), ("witness", witness)):
            raw = encode(obj)
            (p/name).write_bytes(raw)
            (p/(name+".digest")).write_text(hashlib.sha256(raw).hexdigest(), encoding="ascii")
        raw_c = (p/"candidate").read_bytes()
        raw_w = (p/"witness").read_bytes()
        local_match = all(
            hashlib.sha256(raw).hexdigest() == (p/(name+".digest")).read_text(encoding="ascii")
            for name, raw in (("candidate", raw_c), ("witness", raw_w))
        )
        pair_match = local_match and json.loads(raw_c) == json.loads(raw_w)
        review_match = pair_match and hashlib.sha256(raw_w).hexdigest() == hashlib.sha256(encode(fixed)).hexdigest()
    return {"local_match":local_match,"pair_match":pair_match,"review_match":review_match,"actual_authority":False}

def cases():
    return json.loads((Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_membership_witness_rollback_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__ == "__main__":
    for row in cases():
        result=evaluate(row)
        assert result == row["expect"], (row["id"],result)
        print(row["id"], result)
