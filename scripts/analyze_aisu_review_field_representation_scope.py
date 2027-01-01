import json
from pathlib import Path

EXPECTED_LABEL="x"
EXPECTED_PAYLOAD={"a":1,"b":2}

def strict(pairs):
    d={}
    for k,v in pairs:
        if k in d:
            raise ValueError("duplicate key")
        d[k]=v
    return d

def load():
    p=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_field_representation_scope_fixture.json"
    return json.loads(p.read_text(encoding="utf-8"))

def analyze(data):
    out={}
    for r in data["cases"]:
        c,w=r["candidate"],r["witness"]
        labels=[v["label"] for v in (c,w)]
        local_label=all((x.casefold() if r["label_mode"]=="folded" else x)==EXPECTED_LABEL for x in labels)
        try:
            payload=all(json.loads(v["payload"],object_pairs_hook=strict)==EXPECTED_PAYLOAD for v in (c,w))
        except (ValueError,TypeError):
            payload=False
        local=local_label and payload
        out[r["id"]]=(local,payload,local and r["label_mode"]=="raw" and r["payload_mode"]=="semantic")
    return out

if __name__=="__main__":
    print(analyze(load()))
