"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(FIXED)))
            self.end_headers()
            self.wfile.write(FIXED)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as a, HTTPServer(("127.0.0.1",0),Handler) as b:
        target=a if r["target"]=="a" else b
        t=Thread(target=target.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",target.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public")
            res=conn.getresponse()
            body=res.read()
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        match=body==FIXED and res.status==200
        same=("http","127.0.0.1",a.server_port)==("http","127.0.0.1",target.server_port)
        return {"bytes_match":match,"origin_match":same,"observed":match and same,"identity":False,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_equal_body_origin_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
