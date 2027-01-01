import json
from pathlib import Path

FIXTURE = Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_numeric_unit_scope_fixture.json"
def analyze():
    cases = json.loads(FIXTURE.read_text())["cases"]
    counts = dict(pair=0, loose_zero=0, exact_type=0, exact_unit=0, accepted=0)
    for c in cases:
        a, b = (json.loads(c[key]) for key in ("candidate", "witness"))
        pair = c["candidate"] == c["witness"]
        zero = a["n"] == b["n"] == 0
        typed = type(a["n"]) is type(b["n"]) is int and zero
        unit = a.get("unit") == b.get("unit") == "items"
        counts["pair"] += pair
        counts["loose_zero"] += zero
        counts["exact_type"] += typed
        counts["exact_unit"] += unit
        counts["accepted"] += pair and typed and unit
    return counts

if __name__ == "__main__":
    print(analyze())
