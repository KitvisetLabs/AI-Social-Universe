import json, unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_field_key_normalization_collision_fixture.json"
def analyze(d):
    expected=d["policy"]["expected_keys"]
    assert expected==["label","note"]
    result={k:0 for k in d["expected"]}
    collisions=[]
    for c in d["cases"]:
        pairs=c["pairs"]
        raw=[k for k,v in pairs]
        nfc=[unicodedata.normalize("NFC",k) for k in raw]
        nfkc=[unicodedata.normalize("NFKC",k) for k in raw]
        for k,seq in (("raw_collision",raw),("nfc_collision",nfc),("nfkc_collision",nfkc)):
            result[k]+=len(seq)!=len(set(seq))
        result["nfkc_set_match"]+=set(nfkc)==set(expected)
        result["strict_gate"]+=len(raw)==len(expected) and set(raw)==set(expected) and len(raw)==len(set(raw))
        if len(nfkc)!=len(set(nfkc)):
            collisions.append(c["id"])
    return result,collisions
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"))
    r,c=analyze(d)
    assert r==d["expected"],r
    print(r,c)
