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
            self.send_header("Age","8")
            self.end_headers()
            self.wfile.write(BODY)
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=threading.Thread(target=server.handle_request,daemon=True)
        t.start()
        c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
        try:
            c.request("GET","/neutral")
            res=c.getresponse()
            age=int(res.getheader("Age"))
            same=res.read()==BODY
            q,s,n,d=(r[k] for k in ("request","response","now","date"))
            valid=all(type(x) is int for x in (q,s,n,d)) and q<=s<=n and d<=s
            corrected=max(s-d,age+s-q)+n-s if valid else None
            return dict(bytes_match=same,computed_age=corrected,fixture_match=res.status==200 and same and corrected is not None and corrected<10,authority=False)
        finally:
            c.close()
            t.join(timeout=3)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_clock_order_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
