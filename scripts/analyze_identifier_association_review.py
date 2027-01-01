"""R24 synthetic NIP05 association marker only, no identity, DNS or follow mutation."""
from pathlib import Path
import json
import re
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/identifier_association_review.json"

def check(name,profile_key,mapped_key,redirect):
    if redirect is not False or not isinstance(name,str) or not re.fullmatch(r"[a-z0-9_.-]+",name):
        return "hold"
    if not isinstance(profile_key,str) or not isinstance(mapped_key,str) or not re.fullmatch(r"[a-f0-9]{64}",profile_key) or mapped_key!=profile_key:
        return "hold"
    return "association_shape_only"

def annotate(followed_key,case):
    marker=check(case["name"],case["profile_key"],case["mapped_key"],case["redirect"])
    return {"marker":marker,"existing_follow_key":followed_key}

if __name__=="__main__":
    d=json.loads(FIXTURE.read_text())
    assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=annotate(d["followed_key"],c)
        assert result=={"marker":c["expected"],"existing_follow_key":d["followed_key"]}
        print(c["id"],result["marker"])
