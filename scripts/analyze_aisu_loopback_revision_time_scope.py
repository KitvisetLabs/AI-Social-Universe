"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import http.client, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
BODY=b'{"state":"neutral"}'
DATE="Tue, 1 Dec 2026 00:10:00 GMT"
EXPECTED="Tue, 1 Dec 2026 00:00:00 GMT"
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            self.send_response_only(200)
            self.send_header("Date",DATE)
            self.send_header("Content-Length",str(len(BODY)))
            for value in r["modified"]: self.send_header("Last-Modified",value)
            self.end_headers()
            self.wfile.write(BODY)
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=threading.Thread(target=server.handle_request,daemon=True)
        t.start()
        c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
        try:
            c.request("GET","/neutral")
            response=c.getresponse()
            bm=response.read()==BODY
            dm=response.getheader("Date")==DATE
            rm=[v for k,v in response.getheaders() if k.lower()=="last-modified"]==[EXPECTED]
            return dict(bytes_match=bm,message_date_match=dm,revision_claim_match=rm,fixture_match=response.status==200 and bm and dm and rm,authority=False)
        finally:
            c.close()
            t.join(timeout=3)
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_revision_time_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
