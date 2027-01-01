import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_header_body_frame_lengths_fixture.json').read_text())
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    prior=json.loads(body);assert prior['serialization']==f['serialization']
    header=json.dumps(f['serialization'],separators=(',',':')).encode()
    hlen,blen=len(header),len(body)
    r=Counter(dict(cases=0,total_declared_exact=0,typed_declared_exact=0,observed_lengths_exact=0,strict=0,held=0))
    for c in f['cases']:
        h,b=header,body;dh,db=hlen,blen
        if c=='header-length-plus':dh+=1
        elif c=='body-length-plus':db+=1
        elif c=='boundary-shift':dh+=1;db-=1
        elif c=='bool-header-length':dh=True
        elif c=='float-header-length':dh=float(dh)
        elif c=='header-whitespace':h+=b' ';dh=len(h)
        elif c=='body-trailing':b+=b' ';db=len(b)
        elif c=='body-same-length-change':b=b' '+b[1:]
        elif c=='swapped-frames':h,b=body,header;dh,db=len(h),len(b)
        typed=type(dh) is int and type(db) is int
        total=dh+db==hlen+blen;declared=typed and (dh,db)==(hlen,blen);observed=typed and (dh,db)==(len(h),len(b))
        valid=declared and observed and h==header and b==body
        r['cases']+=1;r['total_declared_exact']+=total;r['typed_declared_exact']+=declared;r['observed_lengths_exact']+=observed;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
