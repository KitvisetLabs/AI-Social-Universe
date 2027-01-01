"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
TAG='"fixture-v1"'
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            same=self.headers.get("If-None-Match")==TAG
            self.send_response(304 if same else 200)
            self.send_header("ETag",TAG)
            if not same:
                self.send_header("Content-Type","application/json")
                self.send_header("Content-Length",str(len(FIXED)))
            self.end_headers()
            if not same:
                self.wfile.write(FIXED)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            headers={} if r["tag"] is None else {"If-None-Match":r["tag"]}
            conn.request("GET","/synthetic-public?scope=review",headers=headers)
            res=conn.getresponse()
            validator=res.getheader("ETag")==TAG
            body=res.read()
            result={"status":res.status,"validator":validator,"bytes":len(body),"fresh_body":res.status==200 and validator and body==FIXED,"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_conditional_receipt_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
