import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_pair_table_row_identity_fixture.json').read_text())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    pairs=json.loads(body)['allowed_pairs'];assert pairs==f['allowed_pairs'] and len(pairs)==len(f['row_ids'])
    expected=[dict(id=i,encoding=p[0],version=p[1],source_blob=f['prior_blob']) for i,p in zip(f['row_ids'],pairs)]
    schema={'id':str,'encoding':str,'version':int,'source_blob':str}
    r=Counter(dict(cases=0,typed_rows=0,unique_ids=0,unique_pairs=0,table_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        x=json.loads(json.dumps(expected));b=body
        if c=='duplicate-id-same':x.append(dict(x[0]))
        elif c=='duplicate-id-different':x[1]['id']=x[0]['id']
        elif c=='duplicate-pair-other-id':x.append({**x[0],'id':'pair-03'})
        elif c=='source-alias':x[0]['source_blob']='0'*40
        elif c=='wrong-version':x[0]['version']=3
        elif c=='missing-key':del x[0]['source_blob']
        elif c=='extra-key':x[0]['alias']='pair-01'
        elif c=='reordered':x.reverse()
        elif c=='body-mutated':b=body+b' '
        typed=type(x) is list and all(type(row) is dict and row.keys()==schema.keys() and all(type(row[k]) is t for k,t in schema.items()) for row in x)
        i=typed and len({row['id'] for row in x})==len(x);p=typed and len({(row['encoding'],row['version']) for row in x})==len(x);d=i and p and x==expected;raw=b==body;valid=d and raw
        r['cases']+=1;r['typed_rows']+=typed;r['unique_ids']+=i;r['unique_pairs']+=p;r['table_exact']+=d;r['body_exact']+=raw;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
