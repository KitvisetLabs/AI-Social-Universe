"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import http.client, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
BODY=b'{"state":"neutral"}'
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length",str(len(BODY)))
            self.send_header("Cache-Control","max-age=10")
            for value in r["age"]: self.send_header("Age",value)
            self.end_headers()
            self.wfile.write(BODY)
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=threading.Thread(target=server.handle_request,daemon=True)
        t.start()
        c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
        try:
            c.request("GET","/neutral")
            res=c.getresponse()
            values=[v for k,v in res.getheaders() if k.lower()=="age"]
            age=int(values[0]) if len(values)==1 and values[0].isascii() and values[0].isdigit() and len(values[0])<=3 else None
            same=res.read()==BODY
            return dict(same_bytes=same,reported_age=age,fixture_fresh=res.status==200 and same and res.getheader("Cache-Control")=="max-age=10" and age is not None and age<10,origin_verified=False,authority=False)
        finally:
            c.close()
            t.join(timeout=3)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_age_boundary_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
