"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_neutral_receipt_partial_write import FIXED
def evaluate(r):
    with TemporaryDirectory() as d:
        stage=Path(d)/"stage"
        expected=b"expected"
        stage.write_bytes(expected)
        initial=stage.read_bytes()==expected
        if r["rewrite"] is not None:
            stage.write_bytes(r["rewrite"].encode())
        terminal=stage.read_bytes()==expected
        p=Path(d)/"receipt"
        if initial and terminal:
            p.write_bytes(FIXED)
        return {"initial":initial,"terminal":terminal,"published":p.exists(),"origin_verified":False,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_stage_terminal_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
