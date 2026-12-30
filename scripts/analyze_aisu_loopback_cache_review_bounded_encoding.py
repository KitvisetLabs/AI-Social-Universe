"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib,threading,http.client
from http.server import HTTPServer,BaseHTTPRequestHandler
OBS=b"receiver-observation-v1"
BODY=b'{"state":"neutral"}'
EXPECTED=hashlib.sha256(OBS).hexdigest()
LIMIT=256
def strict_pairs(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError("duplicate")
        result[k]=v
    return result
def matches(path,spec):
    try:
        with path.open("rb") as f:
            data=f.read(LIMIT+1)
        return len(data)<=LIMIT and json.loads(data.decode("utf-8"),object_pairs_hook=strict_pairs)==spec
    except (ValueError,UnicodeError,OSError): return False
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length",str(len(BODY)))
            self.send_header("Age","8")
            self.send_header("Cache-Control","max-age=10")
            self.end_headers()
            self.wfile.write(BODY)
    spec={"revision":"review-v1","source":"receiver-fixture","digest":EXPECTED}
    typ=r["variant"]
    raw=json.dumps(spec).encode("utf-8")
    if typ=="exact-limit": raw=raw+b" "*(LIMIT-len(raw))
    elif typ=="over-limit": raw=raw+b" "*(LIMIT+1-len(raw))
    elif typ=="utf16": raw=json.dumps(spec).encode("utf-16")
    elif typ=="utf8-bom": raw=b"\xef\xbb\xbf"+raw
    elif typ=="invalid-utf8": raw=raw+b"\xff"
    with tempfile.TemporaryDirectory() as tmp:
        obs=Path(tmp)/"obs"
        rec=Path(tmp)/"review.json"
        obs.write_bytes(OBS)
        if typ!="missing": rec.write_bytes(raw)
        om=hashlib.sha256(obs.read_bytes()).hexdigest()==EXPECTED
        rm=matches(rec,spec)
        with HTTPServer(("127.0.0.1",0),Handler) as server:
            t=threading.Thread(target=server.handle_request,daemon=True)
            t.start()
            c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
            try:
                c.request("GET","/neutral")
                res=c.getresponse()
                upper=int(res.getheader("Age"))+1
                same=res.status==200 and res.read()==BODY
                return dict(http_match=same,upper_age=upper,obs_match=om,review_match=rm,fixture_match=same and upper<10 and om and rm,authority=False)
            finally:
                c.close()
                t.join(timeout=3)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_review_bounded_encoding_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
