"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib,threading,http.client
from http.server import HTTPServer,BaseHTTPRequestHandler
OBS=b"receiver-observation-v1"
BODY=b'{"state":"neutral"}'
EXPECTED=hashlib.sha256(OBS).hexdigest()
def strict_pairs(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError("duplicate")
        result[k]=v
    return result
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
    if typ=="old-version": raw=json.dumps(dict(spec,revision="review-v0"))
    elif typ=="extra": raw=json.dumps(dict(spec,extra=True))
    elif typ=="duplicate-source": raw=json.dumps(spec)[:-1]+',"source":"receiver-fixture"}'
    elif typ=="duplicate-digest": raw=json.dumps(spec)[:-1]+',"digest":"'+EXPECTED+'"}'
    elif typ=="invalid-json": raw="{"
    elif typ=="non-object": raw="[]"
    else: raw=json.dumps(spec)
    with tempfile.TemporaryDirectory() as tmp:
        obs=Path(tmp)/"obs"
        rec=Path(tmp)/"review.json"
        obs.write_bytes(OBS)
        rec.write_text(raw,encoding="utf-8")
        om=hashlib.sha256(obs.read_bytes()).hexdigest()==EXPECTED
        try: rm=json.loads(rec.read_text(encoding="utf-8"),object_pairs_hook=strict_pairs)==spec
        except (ValueError,UnicodeError): rm=False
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
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_review_schema_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
