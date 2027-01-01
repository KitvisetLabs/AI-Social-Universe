import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_declaration_digest_length_fixture.json').read_text())
def digest(b):return hashlib.sha256(b).hexdigest()
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    expected=f['expected_declaration'];assert expected==json.loads(body)['expected_declaration']
    canonical=json.dumps(expected,separators=(',',':')).encode();pin=digest(canonical)
    r=Counter(dict(cases=0,self_digest=0,typed_observed_length=0,expected_digest=0,raw_declaration_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        raw=canonical;b=body
        if c=='whitespace-self':raw=json.dumps(expected,indent=2).encode()
        elif c=='reordered-self':raw=json.dumps(dict(reversed(list(expected.items()))),separators=(',',':')).encode()
        elif c=='escaped-self':raw=canonical.replace(b'"algorithm"',b'"\\u0061lgorithm"')
        elif c=='duplicate-self':raw=b'{"algorithm":"sha256",'+canonical[1:]
        elif c=='body-mutated':b=body+b' '
        claim=digest(raw);length=len(raw)
        if c=='wrong-digest':claim='0'*64
        elif c=='wrong-length':length+=1
        elif c=='bool-length':length=True
        elif c=='float-length':length=float(length)
        own=claim==digest(raw);observed=type(length) is int and length==len(raw);d=claim==pin;raw_exact=raw==canonical;m=b==body
        valid=own and observed and d and raw_exact and m
        r['cases']+=1;r['self_digest']+=own;r['typed_observed_length']+=observed;r['expected_digest']+=d;r['raw_declaration_exact']+=raw_exact;r['body_exact']+=m;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
