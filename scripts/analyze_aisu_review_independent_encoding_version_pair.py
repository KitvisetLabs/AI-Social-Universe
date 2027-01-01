import json,hashlib,base64
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_encoding_version_pair_fixture.json').read_text())
def exact(x,y):return x.keys()==y.keys() and all(type(x[k]) is type(v) and x[k]==v for k,v in y.items())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    assert f['expected_declaration']==json.loads(body)['expected_declaration']
    context={**f['expected_context'],'source_blob':f['prior_blob']}
    pin=hashlib.sha256(json.dumps(f['expected_declaration'],separators=(',',':')).encode()).digest()
    def rendition(e):return pin.hex() if e=='hex-lower-v1' else base64.b64encode(pin).decode()
    r=Counter(dict(cases=0,pair_exact=0,context_exact=0,digest_text_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        e,v='hex-lower-v1',1;x=dict(context);b=body
        if c=='base64-v2':e,v='base64-v2',2
        elif c=='hex-v2':v=2
        elif c=='base64-v1':e,v='base64-v2',1
        elif c=='hex-bool':v=True
        elif c=='base64-float':e,v='base64-v2',2.0
        elif c=='wrong-source':x['source_blob']='0'*40
        elif c=='wrong-context':e,v='base64-v2',2;x['purpose']='new-consent'
        elif c=='body-mutated':e,v='base64-v2',2;b=body+b' '
        claim=rendition(e)
        if c=='uppercase-digest':claim=claim.upper()
        pair=type(e) is str and type(v) is int and [e,v] in f['allowed_pairs'];m=exact(x,context);d=claim==rendition(e);raw=b==body
        valid=pair and m and d and raw
        r['cases']+=1;r['pair_exact']+=pair;r['context_exact']+=m;r['digest_text_exact']+=d;r['body_exact']+=raw;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
