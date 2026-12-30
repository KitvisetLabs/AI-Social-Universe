"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
EXPECTED="/synthetic-public?scope=review"
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.server.request_target=self.path
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(FIXED)))
            self.end_headers()
            self.wfile.write(FIXED)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as a:
        t=Thread(target=a.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",a.server_port,timeout=2)
        try:
            conn.request("GET",r["route"])
            res=conn.getresponse()
            body=res.read()
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        match=body==FIXED and res.status==200
        route_match=a.request_target==EXPECTED
        return {"origin":True,"bytes":match,"route_match":route_match,"observed":match and route_match,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_equal_body_route_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
