import json
import unicodedata
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_unicode_label_normalization_scope_fixture.json"
TARGET="Café"
def analyze():
    counts=dict(raw_pair=0,nfc_target_pair=0,nfkc_target_pair=0,canonical_pair=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        for key,value in (("raw_pair",a==b),("nfc_target_pair",unicodedata.normalize("NFC",a)==unicodedata.normalize("NFC",b)==TARGET),
          ("nfkc_target_pair",unicodedata.normalize("NFKC",a)==unicodedata.normalize("NFKC",b)==TARGET),("canonical_pair",a==b==TARGET)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
