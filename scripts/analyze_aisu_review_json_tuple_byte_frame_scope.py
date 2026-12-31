import json,unicodedata
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_json_tuple_byte_frame_scope_fixture.json"
def analyze(d):
    raw_expected=d["expected_raw"].encode("utf-8");e=json.loads(raw_expected);out={k:0 for k in d["expected_counts"]}
    assert len(raw_expected)==d["expected_byte_length"]
    for c in d["cases"]:
        raw=c["raw"].encode("utf-8");parsed=json.loads(raw)
        length=len(raw)==c["declared_bytes"]
        out["byte_length_matches"]+=length
        out["parsed_tuple_matches"]+=parsed==e
        out["nfkc_tuple_matches"]+=[unicodedata.normalize("NFKC",x) for x in parsed]==e
        out["raw_matches"]+=raw==raw_expected
        out["strict_frame"]+=length and raw==raw_expected
    return out
if __name__=="__main__":
    d=json.loads(P.read_text(encoding="utf-8"));r=analyze(d);assert r==d["expected_counts"],r
    print(r)
