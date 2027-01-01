import json,hashlib
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_raw_lexical_source_tuple_fixture.json').read_text())
def run(f):
    b=(ROOT/f['prior_path']).read_bytes();actual=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert actual==f['prior_blob']
    old=json.loads(b)['expected_source'];target=[old['revision'],old['version'],old['channel'],actual];base=json.dumps(target,separators=(',',':'))
    counts=Counter(dict(decoded_equal=0,typed_fields=0,raw_equal=0,strict=0))
    for c in f['cases']:
        a=list(target)
        if c=='bool-version':a[1]=True
        elif c=='float-version':a[1]=1.0
        elif c=='string-version':a[1]='1'
        elif c=='revision-alias':a[0]='r322'
        elif c=='reordered':a[0],a[2]=a[2],a[0]
        raw=json.dumps(a,separators=(',',':'))
        if c=='whitespace':raw=json.dumps(a,indent=2)
        elif c=='escaped-channel':raw=raw.replace('"review"','"re\\u0076iew"')
        d=json.loads(raw);eq=d==target;typed=all(type(x) is type(y) for x,y in zip(d,target));same=raw==base and hashlib.sha256(raw.encode()).digest()==hashlib.sha256(base.encode()).digest()
        counts['decoded_equal']+=eq;counts['typed_fields']+=typed;counts['raw_equal']+=same;counts['strict']+=eq and typed and same
    return dict(counts)
if __name__=='__main__':
    f=load();r=run(f);assert r==f['expected'];print(r)
