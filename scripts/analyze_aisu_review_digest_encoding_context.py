import json,hashlib,re
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def load():return json.loads((ROOT/'research/architecture/aisu_review_digest_encoding_context_fixture.json').read_text())
def pin(path,sha):
    b=(ROOT/path).read_bytes(); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    return json.loads(b)
def run(f):
    old=pin(f['prior_path'],f['prior_blob']); p=pin(old['prior_path'],old['prior_blob'])
    q=pin(p['prior_path'],p['prior_blob']); raw=q['cases'][0]['raw'].encode()
    digest=hashlib.sha256(raw).hexdigest(); expected_context=('lower-hex','sha256',old['prior_blob'])
    counts=Counter(dict(decoded_bytes=0,lexical_lower_hex=0,context_match=0,strict=0))
    for c in f['cases']:
        v=digest; ctx=expected_context
        if c=='uppercase': v=digest.upper()
        elif c=='space': v=digest[:2]+' '+digest[2:]
        elif c=='wrong-digest': v='0'*64
        elif c=='encoding-alias': ctx=('LOWER-HEX',*ctx[1:])
        elif c=='wrong-context': ctx=(*ctx[:2],'0'*40)
        elif c=='byte-list': v=list(bytes.fromhex(digest))
        try: decoded=bytes.fromhex(v)==bytes.fromhex(digest)
        except (ValueError,TypeError): decoded=False
        lexical=type(v) is str and re.fullmatch('[0-9a-f]{64}',v) is not None
        match=ctx==expected_context
        counts['decoded_bytes']+=decoded;counts['lexical_lower_hex']+=lexical;counts['context_match']+=match
        counts['strict']+=decoded and lexical and match and v==digest
    return dict(counts)
if __name__=='__main__':
    f=load(); r=run(f); assert r==f['expected']; print(r)
