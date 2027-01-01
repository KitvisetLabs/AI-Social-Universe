import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_digest_canonical_type_boundary_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob']); d=pin(old['prior_path'],old['prior_blob']); e=pin(d['prior_path'],d['prior_blob']); q=pin(e['prior_path'],e['prior_blob'])
    raw=q['cases'][0]['raw']; target=json.loads(raw); expected_hash=hashlib.sha256(raw.encode()).hexdigest()
    counts=Counter(dict(python_projection_equal=0,exact_types=0,canonical_bytes=0,strict=0))
    for c in f['cases']:
        a=dict(target)
        if c=='bool-version': a['version']=True
        elif c=='float-version': a['version']=1.0
        elif c=='string-version': a['version']='1'
        elif c=='extra-key': a['extra']=None
        elif c=='reordered': a=dict(reversed(list(a.items())))
        data=json.dumps(a,ensure_ascii=False,separators=(',',':')) if c!='whitespace' else json.dumps(a,ensure_ascii=False,indent=2)
        match=json.loads(data)==target
        typed=all(type(a.get(k)) is type(v) for k,v in target.items())
        exact=hashlib.sha256(data.encode()).hexdigest()==expected_hash and data==raw
        counts['python_projection_equal']+=match;counts['exact_types']+=typed;counts['canonical_bytes']+=exact;counts['strict']+=match and typed and exact and set(a)==set(target)
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
