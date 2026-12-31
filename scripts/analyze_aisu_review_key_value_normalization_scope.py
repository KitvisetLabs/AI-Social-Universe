import json
import unicodedata
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_key_value_normalization_scope_fixture.json"
KEY="label"
VALUE="Café"
def analyze():
    counts=dict(raw_pair=0,exact_key_pair=0,nfc_value_pair=0,nfkc_both_pair=0,key_and_nfc_value=0,canonical_pair=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        both=(a,b)
        key=all(x["key"]==KEY for x in both)
        value=all(unicodedata.normalize("NFC",x["value"])==VALUE for x in both)
        normalized=all(unicodedata.normalize("NFKC",x["key"])==KEY and unicodedata.normalize("NFKC",x["value"])==VALUE for x in both)
        exact=all(x["key"]==KEY and x["value"]==VALUE for x in both)
        for k,v in (("raw_pair",a==b),("exact_key_pair",key),("nfc_value_pair",value),("nfkc_both_pair",normalized),
                    ("key_and_nfc_value",key and value),("canonical_pair",exact)):
            counts[k]+=v
    return counts
if __name__=="__main__":
    print(analyze())
