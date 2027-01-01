import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_digest_algorithm_version_fixture.json').read_text())
def enc(x):return json.dumps(x,separators=(',',':')).encode()
def exact(x,y):return x.keys()==y.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in y.items())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    expected=f['expected_declaration'];assert exact(expected,{'algorithm':'sha256','version':1,'serialization':'compact-json'})
    envelope={'source_blob':f['prior_blob'],'length':len(body),'digest':hashlib.sha256(body).hexdigest()}
    raw_expected=enc(envelope);pin=hashlib.sha256(raw_expected).hexdigest()
    r=Counter(dict(cases=0,self_digest=0,declaration_exact=0,envelope_exact=0,strict=0,held=0))
    for c in f['cases']:
        h=dict(expected);x=dict(envelope)
        if c=='sha512-self':h['algorithm']='sha512'
        elif c=='uppercase-algorithm':h['algorithm']='SHA256'
        elif c=='numeric-algorithm':h['algorithm']=256
        elif c=='missing-algorithm':del h['algorithm']
        elif c=='bool-version':h['version']=True
        elif c=='float-version':h['version']=1.0
        elif c=='envelope-mutation':x['length']+=1
        elif c=='extra-declaration':h['alternate']='sha256'
        raw=enc(x);algo=h.get('algorithm')
        calculated=hashlib.new(algo,raw).hexdigest() if type(algo) is str and algo in ('sha256','sha512') else None
        claim='0'*64 if c=='wrong-digest' else calculated
        own=calculated is not None and claim==calculated;decl=exact(h,expected);env=raw==raw_expected
        valid=own and decl and env and claim==pin
        r['cases']+=1;r['self_digest']+=own;r['declaration_exact']+=decl;r['envelope_exact']+=env;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
