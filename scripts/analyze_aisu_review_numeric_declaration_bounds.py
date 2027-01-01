import json
from pathlib import Path
FIXTURE = Path(__file__).resolve().parents[1] / "research/architecture/aisu_review_numeric_declaration_bounds_fixture.json"
def analyze():
    counts = dict(pair=0, own_bounds=0, pinned_bounds=0, unit=0, accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b = c["candidate"],c["witness"]
        pair = a == b
        own = all(type(x["n"]) is int and x["declared_min"] <= x["n"] <= x["declared_max"] for x in (a,b))
        pin = all(type(x["n"]) is int and 0 <= x["n"] <= 2 and (x["declared_min"],x["declared_max"]) == (0,2) for x in (a,b))
        unit = a["unit"] == b["unit"] == "items"
        counts["pair"] += pair
        counts["own_bounds"] += own
        counts["pinned_bounds"] += pin
        counts["unit"] += unit
        counts["accepted"] += pair and own and pin and unit
    return counts
if __name__ == "__main__":
    print(analyze())
