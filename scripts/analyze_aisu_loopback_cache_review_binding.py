"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import http.client, threading, tempfile, hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
BODY=b'{"state":"neutral"}'
OBS=b"receiver-observation-v1"
EXPECTED=hashlib.sha256(OBS).hexdigest()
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
    with tempfile.TemporaryDirectory() as tmp:
        obs=Path(tmp)/"obs"
        rec=Path(tmp)/"review.json"
        obs.write_bytes(OBS)
        v={"revision":"review-v1","source":r["source"]}
        if r["digest"] is not None: v["digest"]=EXPECTED if r["digest"]=="correct" else "0"*64
        rec.write_text(json.dumps(v),encoding="utf-8")
        observed=hashlib.sha256(obs.read_bytes()).hexdigest()
        om=observed==EXPECTED
        rm=json.loads(rec.read_text(encoding="utf-8"))=={"revision":"review-v1","source":"receiver-fixture","digest":EXPECTED}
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
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_review_binding_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
