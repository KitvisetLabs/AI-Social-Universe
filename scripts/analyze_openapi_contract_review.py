"""Offline review subset of OAS 3.1.1 §§3.5,4.1,4.8.1–2,4.8.8; not a parser/router.
OAI/Linux Foundation Apache-2.0 https://spec.openapis.org/oas/v3.1.1.html (2024-10-24).
"""
import json
import re
from pathlib import Path
FILE = Path(__file__).resolve().parents[1] / 'research/architecture/openapi_contract_review.json'
SEG = re.compile(r'(?:[A-Za-z0-9_-]+|\{[A-Za-z0-9_-]+\})')
def classify(spec, doc, paths):
    if not isinstance(spec, str) or not re.fullmatch(r'3\.1\.[0-9]+', spec):
        return 'hold'
    if not isinstance(doc, str) or not doc or not paths:
        return 'hold'
    parsed = []
    for path in paths:
        if not isinstance(path, str) or not path.startswith('/'):
            return 'hold'
        parts = path.split('/')[1:]
        if not all(SEG.fullmatch(part) for part in parts):
            return 'hold'
        parsed.append(tuple(None if p.startswith('{') else p for p in parts))
    for i, a in enumerate(parsed):
        for b in parsed[i+1:]:
            if a == b:
                return 'hold'
            overlap = len(a) == len(b) and all(x is None or y is None or x == y for x,y in zip(a,b))
            if overlap and None in a and None in b:
                return 'hold'
    return 'marked-shape'
def evaluate():
    d=json.loads(FILE.read_text())
    assert all(d[x] is None for x in ('actual_endpoint','actual_server','actual_validation'))
    return [(row[0],classify(*row[1:4]),row[4]) for row in d['cases']]
if __name__ == '__main__':
    for name, got, expected in evaluate():
        print(name,got)
        assert got == expected
