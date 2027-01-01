import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_pair_table_duplicate_schema_fixture.json').read_text())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    expected=json.loads(body)['allowed_pairs'];assert expected==f['allowed_pairs']
    context={**f['expected_context'],'table_blob':f['prior_blob']}
    r=Counter(dict(cases=0,typed_table=0,unique_typed_table=0,table_exact=0,context_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        x=json.loads(json.dumps(expected));h=dict(context);b=body
        if c=='duplicate-row':x.append(x[0][:])
        elif c=='bool-alias-row':x.append([x[0][0],True])
        elif c=='unknown-row':x.append(['unknown',3])
        elif c=='missing-row':x.pop()
        elif c=='reordered':x.reverse()
        elif c=='extra-member':x[0].append('extra')
        elif c=='wrong-type':x[0][1]='1'
        elif c=='context-alias':h['purpose']='new-consent'
        elif c=='body-mutated':b=body+b' '
        typed=type(x) is list and all(type(row) is list and len(row)==2 and type(row[0]) is str and type(row[1]) is int for row in x)
        unique=typed and len({tuple(row) for row in x})==len(x);d=unique and x==expected
        m=h.keys()==context.keys() and all(type(h[k]) is type(v) and h[k]==v for k,v in context.items());raw=b==body
        valid=d and m and raw
        r['cases']+=1;r['typed_table']+=typed;r['unique_typed_table']+=unique;r['table_exact']+=d;r['context_exact']+=m;r['body_exact']+=raw;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
