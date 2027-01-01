import json,hashlib,re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_receipt_digest_value_type_fixture.json').read_text())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    expected=f['expected_declaration'];assert expected==json.loads(body)['expected_declaration']
    canonical=json.dumps(expected,separators=(',',':')).encode();pin=hashlib.sha256(canonical).hexdigest()
    r=Counter(dict(cases=0,lexical_digest=0,expected_digest=0,typed_length=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        x={'digest':pin,'length':len(canonical)};b=body
        if c=='uppercase-digest':x['digest']=pin.upper()
        elif c=='list-digest':x['digest']=[pin]
        elif c=='null-digest':x['digest']=None
        elif c=='numeric-digest':x['digest']=int(pin,16)
        elif c=='missing-digest':del x['digest']
        elif c=='wrong-digest':x['digest']='0'*64
        elif c=='leading-space':x['digest']=' '+pin
        elif c=='bool-length':x['length']=True
        elif c=='body-mutated':b=body+b' '
        v=x.get('digest');lex=type(v) is str and re.fullmatch('[0-9a-f]{64}',v) is not None
        d=lex and v==pin;l=type(x['length']) is int and x['length']==len(canonical);m=b==body
        valid=d and l and m
        r['cases']+=1;r['lexical_digest']+=lex;r['expected_digest']+=d;r['typed_length']+=l;r['body_exact']+=m;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
