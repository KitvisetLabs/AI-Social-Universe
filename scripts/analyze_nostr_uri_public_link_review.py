"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from html.parser import HTMLParser
from analyze_nostr_public_bech32_review import decode_public
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.candidates=[]
    def handle_starttag(self,tag,attrs):
        if tag!="link":
            return
        d=dict(attrs)
        if set((d.get("rel") or "").lower().split()) & {"me","author"}:
            self.candidates.append(d.get("href") if len(d)==len(attrs) else None)
def evaluate(r):
    p=Links()
    p.feed(r["html"])
    if len(p.candidates)!=1:
        return "hold"
    href=p.candidates[0]
    if not isinstance(href,str) or not href.startswith("nostr:"):
        return "hold"
    return "public_shape_only" if decode_public(href[6:]) else "hold"

def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/nostr_uri_public_link_review_fixture.json").read_text(encoding="utf-8"))["cases"]

if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
