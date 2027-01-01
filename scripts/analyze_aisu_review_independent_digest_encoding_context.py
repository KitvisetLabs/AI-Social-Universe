import json,hashlib,base64,binascii
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_digest_encoding_context_fixture.json').read_text())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    expected=f['expected_declaration'];assert expected==json.loads(body)['expected_declaration']
    raw=json.dumps(expected,separators=(',',':')).encode();pin=hashlib.sha256(raw).digest();canonical=pin.hex()
    r=Counter(dict(cases=0,decoded_digest_equal=0,encoding_exact=0,text_exact=0,body_exact=0,strict=0,held=0))
    for c in f['cases']:
        x={'encoding':f['expected_encoding'],'digest':canonical};b=body
        if c=='base64-declared':x['encoding']='base64-v1';x['digest']=base64.b64encode(pin).decode()
        elif c=='base64-mislabeled':x['digest']=base64.b64encode(pin).decode()
        elif c=='uppercase':x['digest']=canonical.upper()
        elif c=='trailing-space':x['digest']=canonical+' '
        elif c=='wrong-digest':x['digest']='0'*64
        elif c=='missing-encoding':del x['encoding']
        elif c=='alias-encoding':x['encoding']='HEX-LOWER-V1'
        elif c=='body-mutated':b=body+b' '
        elif c=='bytes-value':x['digest']=canonical.encode()
        v=x['digest'];encoding=x.get('encoding');decoded=None
        if type(v) is str:
            try:
                if encoding=='hex-lower-v1':decoded=bytes.fromhex(v)
                elif encoding=='base64-v1':decoded=base64.b64decode(v,validate=True)
            except (ValueError,binascii.Error):pass
        d=decoded==pin;e=type(encoding) is str and encoding==f['expected_encoding'];t=type(v) is str and v==canonical;m=b==body
        valid=d and e and t and m
        r['cases']+=1;r['decoded_digest_equal']+=d;r['encoding_exact']+=e;r['text_exact']+=t;r['body_exact']+=m;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
