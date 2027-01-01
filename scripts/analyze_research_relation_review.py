"""R33 bounded synthetic DataCite relation vocabulary markers, no real DOI or schema conformance."""
from pathlib import Path
import json
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/research_relation_review.json"
def classify(nodes,left,rel,right):
    if left==right or left not in nodes or right not in nodes: return "hold"
    a,b=nodes[left],nodes[right]; x,y=a["type"],b["type"]
    good=(rel=="HasVersion" and (x,y)==("family","version")) or (rel=="IsVersionOf" and (x,y)==("version","family"))
    if rel=="IsNewVersionOf" and (x,y)==("version","version"): good=a["version"]>b["version"] and a["language"]==b["language"]
    if rel=="IsPreviousVersionOf" and (x,y)==("version","version"): good=a["version"]<b["version"] and a["language"]==b["language"]
    if rel=="IsTranslationOf" and (x,y)==("translation","version"): good=a["language"]!=b["language"]
    if rel=="HasTranslation" and (x,y)==("version","translation"): good=a["language"]!=b["language"]
    return "marked_relation_only" if good else "hold"
if __name__=="__main__":
    d=json.loads(FIXTURE.read_text()); assert all(v is None for v in d["actual"].values())
    for a,r,b,e in d["cases"]:
        result=classify(d["nodes"],a,r,b); assert result==e; print(a,r,b,result)
