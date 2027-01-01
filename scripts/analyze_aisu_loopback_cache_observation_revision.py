"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import http.client, threading, tempfile, hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
BODY=b'{"state":"neutral"}'
OBS=b"receiver-observation-v1"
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
        review=Path(tmp)/"review"
        obs.write_bytes(OBS)
        if r["revision"] is not None: review.write_bytes(r["revision"].encode("ascii"))
        om=hashlib.sha256(obs.read_bytes()).digest()==hashlib.sha256(OBS).digest()
        rm=review.is_file() and review.read_bytes()==b"review-v1"
        with HTTPServer(("127.0.0.1",0),Handler) as server:
            t=threading.Thread(target=server.handle_request,daemon=True)
            t.start()
            c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
            try:
                c.request("GET","/neutral")
                res=c.getresponse()
                upper=int(res.getheader("Age"))+1
                same=res.read()==BODY
                return dict(same_http_bytes=same,upper_age=upper,observation_match=om,revision_match=rm,fixture_match=res.status==200 and same and upper<10 and om and rm,authority=False)
            finally:
                c.close()
                t.join(timeout=3)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_observation_revision_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
