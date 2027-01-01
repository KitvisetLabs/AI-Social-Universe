import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_encoding_pair_table_revision_fixture.json').read_text())
def exact(x,y):return x.keys()==y.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in y.items())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    table=json.loads(body)['allowed_pairs'];assert table==f['allowed_pairs']
    expected={**f['expected_context'],'table_blob':f['prior_blob']}
    r=Counter(dict(cases=0,pair_exact=0,context_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        e,v='hex-lower-v1',1;x=dict(expected);b=body
        if c=='canonical-base64':e,v='base64-v2',2
        elif c=='wrong-table-revision':x['table_revision']='other'
        elif c=='wrong-table-blob':x['table_blob']='0'*40
        elif c=='bool-schema':x['schema_version']=True
        elif c=='unlisted-pair':v=2
        elif c=='bool-pair':v=True
        elif c=='wrong-context':x['purpose']='new-consent'
        elif c=='extra-field':x['claimed_consent']=True
        elif c=='body-mutated':b=body+b' '
        pair=type(e) is str and type(v) is int and [e,v] in table;m=exact(x,expected);raw=b==body;valid=pair and m and raw
        r['cases']+=1;r['pair_exact']+=pair;r['context_exact']+=m;r['body_exact']+=raw;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
