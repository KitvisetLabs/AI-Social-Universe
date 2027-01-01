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
            self.send_response(r["status"])
            for v in r["types"]:
                self.send_header("Content-Type",v)
            self.send_header("Content-Length",str(len(FIXED)))
            self.end_headers()
            self.wfile.write(FIXED)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as a:
        t=Thread(target=a.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",a.server_port,timeout=2)
        reads=0
        observed=False
        try:
            conn.request("GET","/synthetic-public")
            res=conn.getresponse()
            types=[v for k,v in res.getheaders() if k.lower()=="content-type"]
            if res.status==200 and types==["application/json"]:
                reads+=1
                observed=res.read()==FIXED
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return {"reads":reads,"observed":observed,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_public_content_gate_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
