"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def respond(self,body):
            self.server.observed_method=self.command
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(FIXED)))
            self.end_headers()
            if body:
                self.wfile.write(FIXED)
        def do_GET(self):
            self.respond(True)
        def do_HEAD(self):
            self.respond(False)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request(r["method"],"/synthetic-public?scope=review")
            res=conn.getresponse()
            metadata=res.status==200 and res.getheader("Content-Type")=="application/json" and res.getheader("Content-Length")==str(len(FIXED))
            body=res.read()
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        method_match=server.observed_method=="GET"
        return {"same_metadata":metadata,"body_bytes":len(body),"method_match":method_match,"observed":metadata and body==FIXED and method_match,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_method_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
