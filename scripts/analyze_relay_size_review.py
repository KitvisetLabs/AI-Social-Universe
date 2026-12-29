"""R26 offline synthetic advertised size boundaries, not a relay interaction."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/relay_size_review.json"
def check(text,caps):
    size=len(json.dumps(["EVENT",{"content":text}],ensure_ascii=False,separators=(",",":")).encode("utf-8"))
    n=len(text)
    bytecap,charcap=caps.get("max_message_length"),caps.get("max_content_length")
    if any(type(x) is not int or x<0 for x in (bytecap,charcap)):
        status="hold_unknown_limits"
    elif n>charcap:
        status="hold_content_chars"
    elif size>bytecap:
        status="hold_message_bytes"
    else:
        status="under_advertised_bounds_only"
    return status,size,n
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for c in d["cases"]:
        result=check(c["content"],c.get("limits",d["limits"]))
        assert result==(c["expected"],c["expected_bytes"],c["expected_codepoints"])
        print(c["id"],result)
