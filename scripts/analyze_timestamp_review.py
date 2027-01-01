"""R21 offline timestamp metadata, RFC3339 subset plus RFC9557 offset-sense; no trust decisions."""
from datetime import datetime, timezone
from pathlib import Path
import json
import re
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/timestamp_review.json"
PATTERN=re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])")

def normalize(value):
    match=PATTERN.fullmatch(value) if isinstance(value,str) else None
    if not match:
        return None,None
    offset=match[1]
    category={"Z":"local_offset_unknown","-00:00":"legacy_local_offset_unknown","+00:00":"utc_preferred"}.get(offset,"explicit_nonzero_offset")
    try:
        utc=datetime.fromisoformat(value.replace("Z","+00:00")).astimezone(timezone.utc).isoformat()
    except (ValueError,OverflowError):
        return None,None
    return utc,category

if __name__=="__main__":
    for value,utc,category in json.loads(FIXTURE.read_text())["cases"]:
        result=normalize(value)
        assert result==(utc,category)
        print(value,result)
