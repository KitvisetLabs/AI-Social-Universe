"""AISU-R20: original synthetic RFC 4647 basic filtering subset; see fixture source and limits."""
import json
import re
from pathlib import Path
FIXTURE = Path(__file__).resolve().parents[1] / "research/architecture/language_filter_review.json"

def filter_ids(records, query):
    if not isinstance(query, str) or not re.fullmatch(r"\*|[A-Za-z]{1,8}(?:-[A-Za-z0-9]{1,8})*", query):
        return None
    q = query.lower()
    return [key for key, tag in records if tag is not None and (q == "*" or tag.lower() == q or tag.lower().startswith(q + "-"))]

if __name__ == "__main__":
    data = json.loads(FIXTURE.read_text())
    for query, expected in data["cases"]:
        result = filter_ids(data["records"], query)
        assert result == expected, (query, result, expected)
        print(query, result)
