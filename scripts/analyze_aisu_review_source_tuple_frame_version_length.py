import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_source_tuple_frame_version_length_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob']);source=pin(old['prior_path'],old['prior_blob'])['expected_source']
    target=[source['revision'],source['version'],source['channel'],old['prior_blob']]; raw=json.dumps(target,separators=(',',':')).encode(); header=f['declared_frame']
    counts=Counter(dict(typed_header=0,self_length=0,exact_length=0,raw_equal=0,strict=0))
    for c in f['cases']:
        h=dict(header);data=raw;offset=0
        if c=='bool-version':h['version']=True
        elif c=='float-version':h['version']=1.0
        elif c=='encoding-alias':h['encoding']='utf-8'
        elif c=='length-offset':offset=1
        elif c=='whitespace-self-consistent':data=json.dumps(target,indent=2).encode()
        elif c=='reordered-self-consistent':data=json.dumps(list(reversed(target)),separators=(',',':')).encode()
        length=len(data)+offset;typed=h==header and all(type(h[k]) is type(v) for k,v in header.items());self_len=length==len(data);exact_len=length==len(raw);match=data==raw
        counts['typed_header']+=typed;counts['self_length']+=self_len;counts['exact_length']+=exact_len;counts['raw_equal']+=match;counts['strict']+=typed and self_len and exact_len and match
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
