import json
from pathlib import Path
FIXTURE=Path(__file__).resolve().parents[1]/"research/architecture/aisu_review_token_schema_preparse_scope_fixture.json"
def analyze():
    counts=dict(pair=0,token_string_pair=0,declared_int_pair=0,schema_pair=0,parsed_int_pair=0,accepted=0)
    for c in json.loads(FIXTURE.read_text())["cases"]:
        a,b=c["candidate"],c["witness"]
        pair=a==b
        token=all(type(x["token"]) is str for x in (a,b))
        declared=all(type(x["declared_type"]) is str and x["declared_type"]=="int" for x in (a,b))
        schema=token and declared
        parsed=False
        if schema:
            try:
                parsed=all(type(json.loads(x["token"])) is int for x in (a,b))
            except (ValueError,TypeError):
                parsed=False
        accepted=pair and schema and parsed and all(x["token"]=="-0" for x in (a,b))
        for key,value in (("pair",pair),("token_string_pair",token),("declared_int_pair",declared),
                          ("schema_pair",schema),("parsed_int_pair",parsed),("accepted",accepted)):
            counts[key]+=value
    return counts
if __name__=="__main__":
    print(analyze())
