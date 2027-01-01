"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analyze_nostr_neutral_receipt_partial_write import FIXED
def publish(path,stage,phase):
    stage.write_bytes(FIXED)
    if phase=="before":
        raise OSError("synthetic before")
    stage.replace(path)
    if phase=="after":
        raise OSError("synthetic after")
def evaluate(r):
    with TemporaryDirectory() as d:
        p=Path(d)/"receipt"
        s=Path(d)/"stage"
        if r["old"]:
            p.write_bytes(FIXED)
        current=False
        try:
            publish(p,s,r["phase"])
            current=True
        except OSError:
            pass
        return {"exists":p.exists(),"exact":p.exists() and p.read_bytes()==FIXED,"current":current,"stage":s.exists(),"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_neutral_receipt_staged_replace_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
