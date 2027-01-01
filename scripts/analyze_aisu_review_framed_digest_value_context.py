import hashlib,json
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load(): return json.loads((ROOT/'research/architecture/aisu_review_framed_digest_value_context_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==f['prior_blob']
    p=f['expected_context']; raw=json.dumps([p['revision'],p['version'],p['channel'],f['prior_blob']],separators=(',',':')).encode()
    d=hashlib.sha256(raw).hexdigest()
    expected={**p,'source_blob':f['prior_blob']}
    counts=Counter(dict(cases=0,digest_exact=0,context_exact=0,strict=0,held=0))
    for c in f['cases']:
        x={**expected,'digest':d}
        if c=='uppercase-digest': x['digest']=d.upper()
        elif c=='digest-array': x['digest']=[d]
        elif c=='digest-null': x['digest']=None
        elif c=='digest-missing': del x['digest']
        elif c=='source-alias': x['source_blob']='0'*40
        elif c=='version-bool': x['version']=True
        elif c=='wrong-channel': x['channel']='main'
        elif c=='extra-field': x['alias']='review'
        v=x.pop('digest',None)
        a=type(v) is str and v==d
        m=x.keys()==expected.keys() and all(type(x[k]) is type(z) and x[k]==z for k,z in expected.items())
        counts['cases']+=1;counts['digest_exact']+=a;counts['context_exact']+=m;counts['strict']+=a and m;counts['held']+=not(a and m)
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
