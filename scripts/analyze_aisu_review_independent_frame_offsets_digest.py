import json,hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_independent_frame_offsets_digest_fixture.json').read_text())
def exact(x,y):
    if type(x) is not type(y):return False
    if isinstance(y,dict):return x.keys()==y.keys() and all(exact(x[k],v) for k,v in y.items())
    if isinstance(y,list):return len(x)==len(y) and all(exact(q,v) for q,v in zip(x,y))
    return x==y
def run(f):
    body=(ROOT/f['prior_path']).read_bytes();assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==f['prior_blob']
    prior=json.loads(body);assert prior['serialization']==f['serialization']
    header=json.dumps(f['serialization'],separators=(',',':')).encode()
    expected={'header':[0,len(header)],'body':[len(header),len(body)]}
    digests={'header':hashlib.sha256(header).hexdigest(),'body':hashlib.sha256(body).hexdigest()}
    r=Counter(dict(cases=0,range_exact=0,digest_claim_exact=0,raw_segments_exact=0,strict=0,held=0))
    for c in f['cases']:
        ranges=json.loads(json.dumps(expected));claim=dict(digests);h,b=header,body
        if c=='overlap':ranges['body'][0]-=1
        elif c=='gap':ranges['body'][0]+=1
        elif c=='swapped-labels':ranges['header'],ranges['body']=ranges['body'],ranges['header']
        elif c=='offset-bool':ranges['header'][0]=False
        elif c=='offset-float':ranges['body'][0]=float(ranges['body'][0])
        elif c=='wrong-header-digest':claim['header']='0'*64
        elif c=='wrong-body-digest':claim['body']='0'*64
        elif c=='body-same-length-change':b=b' '+b[1:]
        elif c=='swapped-bytes':h,b=body,header
        m=exact(ranges,expected);d=exact(claim,digests);raw=h==header and b==body
        valid=m and d and raw and claim['header']==hashlib.sha256(h).hexdigest() and claim['body']==hashlib.sha256(b).hexdigest()
        r['cases']+=1;r['range_exact']+=m;r['digest_claim_exact']+=d;r['raw_segments_exact']+=raw;r['strict']+=valid;r['held']+=not valid
    return dict(r)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
