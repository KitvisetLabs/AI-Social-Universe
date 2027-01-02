"""Synthetic non-ASCII raw envelope UTF8/codepoint distinction."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def result():
    f=json.loads((ROOT/"research/architecture/aisu_review_city_game_nonascii_byte_codepoint_fixture.json").read_text())
    raw=(ROOT/f["prior_path"]).read_bytes()
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["prior_blob"]
    old=json.loads(raw)
    base=next(c["receipt"]["raw"] for c in old["cases"] if c["id"]=="ordered-exact")
    labels={"thai":"เอกสาร","composed":"café","decomposed":"café","astral":"🧪"}
    binding={"thai":"thai","composed":"composed","decomposed":"decomposed","astral":"astral","codepoint-as-bytes":"thai","utf16-units":"astral","normalize-composition":"decomposed","escape-text":"thai","label-swap":"composed","wrong-encoding":"thai","bad-digest":"astral","wrong-source":"thai"}
    assert f["binding"]==binding and f["labels"]==labels
    decisions={}
    for c in f["cases"]:
        label=binding[c["id"]]; ref=base+"|"+labels[label]; b=ref.encode("utf-8")
        expected=dict(source="ordered-exact",encoding="utf8",label_id=label,raw=ref,byte_length=len(b),codepoints=len(ref),digest=hashlib.sha256(b).hexdigest())
        x=c["receipt"]
        match=type(x["byte_length"]) is int and type(x["codepoints"]) is int and x==expected
        decisions[c["id"]]="synthetic-match" if match else "held"
    n=len(decisions); matched=sum(x=="synthetic-match" for x in decisions.values())
    return dict(cases=n,matched=matched,held=n-matched,decisions=decisions)
if __name__=="__main__": print(json.dumps(result(),sort_keys=True))
