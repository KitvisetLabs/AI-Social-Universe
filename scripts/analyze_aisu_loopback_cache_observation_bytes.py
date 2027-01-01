"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import http.client, threading, tempfile
from http.server import BaseHTTPRequestHandler, HTTPServer
BODY=b'{"state":"neutral"}'
EXPECTED=b"receiver-observation-v1"
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length",str(len(BODY)))
            self.send_header("Cache-Control","max-age=10")
            self.send_header("Age","8")
            self.end_headers()
            self.wfile.write(BODY)
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"observation"
        if r["artifact"] is not None:
            path.write_bytes(r["artifact"].encode("utf-8"))
        exact=path.is_file() and path.read_bytes()==EXPECTED
        with HTTPServer(("127.0.0.1",0),Handler) as server:
            t=threading.Thread(target=server.handle_request,daemon=True)
            t.start()
            c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
            try:
                c.request("GET","/neutral")
                res=c.getresponse()
                upper=int(res.getheader("Age"))+1
                same=res.read()==BODY
                return dict(same_http_bytes=same,upper_age=upper,labels_match=True,artifact_match=exact,fixture_match=res.status==200 and same and upper<10 and exact,authority=False)
            finally:
                c.close()
                t.join(timeout=3)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_observation_bytes_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
