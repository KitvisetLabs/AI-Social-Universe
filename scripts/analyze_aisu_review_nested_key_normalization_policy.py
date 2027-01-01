import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_nested_key_normalization_policy_fixture.json"
def validate(raw,transform):
    def hook(pairs):
        keys=[transform(k) for k,v in pairs]
        if len(keys)!=len(set(keys)):raise ValueError("duplicate")
        return dict(pairs)
    try:json.loads(raw,object_pairs_hook=hook);return True
    except ValueError:return False
def analyze(d):
    out={k:0 for k in d["expected_counts"]}
    policies={"decoded_unique":lambda x:x,"nfc_unique":lambda x:unicodedata.normalize("NFC",x),"nfkc_unique":lambda x:unicodedata.normalize("NFKC",x),"nfkc_casefold_unique":lambda x:unicodedata.normalize("NFKC",x).casefold()}
    for c in d["cases"]:
        for k,fn in policies.items():out[k]+=validate(c["raw"],fn)
        out["exact_raw"]+=c["raw"]==d["expected_raw"]
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
