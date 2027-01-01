import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_encoding_version_source_fixture.json').read_text())
def exact(x,y):return x.keys()==y.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in y.items())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    p=json.loads(body);assert p['expected_encoding']==f['expected_encoding'] and p['expected_declaration']==f['expected_declaration']
    expected={'encoding':f['expected_encoding'],'encoding_version':f['encoding_version'],'source_blob':f['prior_blob']}
    raw=json.dumps(f['expected_declaration'],separators=(',',':')).encode();pin=hashlib.sha256(raw).hexdigest()
    r=Counter(dict(cases=0,exact_header=0,exact_digest=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        x=dict(expected);claim=pin;b=body
        if c=='version-bool':x['encoding_version']=True
        elif c=='version-float':x['encoding_version']=1.0
        elif c=='version-string':x['encoding_version']='1'
        elif c=='wrong-encoding':x['encoding']='base64-v1'
        elif c=='missing-encoding':del x['encoding']
        elif c=='wrong-source':x['source_blob']='0'*40
        elif c=='extra-field':x['claimed_consent']=True
        elif c=='uppercase-digest':claim=pin.upper()
        elif c=='body-mutated':b=body+b' '
        h=exact(x,expected);d=type(claim) is str and claim==pin;m=b==body;valid=h and d and m
        r['cases']+=1;r['exact_header']+=h;r['exact_digest']+=d;r['body_exact']+=m;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
