import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_projection_witness_preservation_fixture.json"
def analyze(d):
    expected=d["witness"]
    out={k:0 for k in d["expected"]}
    for c in d["cases"]:
        raw=c["pairs"]
        proj={unicodedata.normalize("NFKC",k):unicodedata.normalize("NFC",v) for k,v in raw}
        projected=proj==d["projection_expected"]
        exact=raw==expected
        keys=[k for k,v in raw]
        keyset=len(keys)==len(set(keys)) and set(keys)=={k for k,v in expected}
        out["normalized_projection"]+=projected
        out["raw_ordered_witness"]+=exact
        out["exact_key_set"]+=keyset
        out["exact_gate"]+=projected and exact and keyset
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r=analyze(d);assert r==d["expected"],r
    print(r)
