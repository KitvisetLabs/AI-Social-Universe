"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_neutral_receipt_partial_write import FIXED
def evaluate(r):
    with TemporaryDirectory() as d:
        first=Path(d)/"stage-a"
        second=first if r["shared"] else Path(d)/"stage-b"
        first.write_bytes(b"synthetic-attempt-a")
        second.write_bytes(b"synthetic-attempt-b")
        match=first.read_bytes()==b"synthetic-attempt-a"
        public=Path(d)/"receipt"
        if match:
            public.write_bytes(FIXED)
        if public.exists():
            assert public.read_bytes()==FIXED
        return {"first_match":match,"published":public.exists(),"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_stage_collision_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
