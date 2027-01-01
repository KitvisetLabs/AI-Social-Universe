"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import http.client, threading, tempfile, hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
BODY=b'{"state":"neutral"}'
EXPECTED=hashlib.sha256(b"receiver-observation-v1").hexdigest()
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
        path=Path(tmp)/"obs"
        claim=Path(tmp)/"claim"
        encoded=r["artifact"].encode("utf-8")
        path.write_bytes(encoded)
        claim.write_text(hashlib.sha256(encoded).hexdigest(),encoding="ascii")
        observed=hashlib.sha256(path.read_bytes()).hexdigest()
        selfmatch=observed==claim.read_text(encoding="ascii")
        fixed=observed==EXPECTED
        with HTTPServer(("127.0.0.1",0),Handler) as server:
            t=threading.Thread(target=server.handle_request,daemon=True)
            t.start()
            c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
            try:
                c.request("GET","/neutral")
                res=c.getresponse()
                upper=int(res.getheader("Age"))+1
                same=res.read()==BODY
                return dict(same_http_bytes=same,upper_age=upper,producer_digest_match=selfmatch,fixed_digest_match=fixed,fixture_match=res.status==200 and same and upper<10 and fixed and selfmatch,authority=False)
            finally:
                c.close()
                t.join(timeout=3)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_observation_common_writer_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
