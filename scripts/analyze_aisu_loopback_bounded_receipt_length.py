"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection,IncompleteRead
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            mode=r["mode"]
            if mode!="missing":
                self.send_header("Content-Length",str(len(FIXED)+1 if mode=="oversize" else len(FIXED)))
            if mode=="duplicate":
                self.send_header("Content-Length",str(len(FIXED)))
            self.end_headers()
            self.wfile.write(FIXED[:-1] if mode=="truncated" else FIXED)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as a:
        t=Thread(target=a.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",a.server_port,timeout=2)
        reads=0
        observed=incomplete=False
        try:
            conn.request("GET","/synthetic-public")
            res=conn.getresponse()
            lengths=[v for k,v in res.getheaders() if k.lower()=="content-length"]
            if res.status==200 and lengths==[str(len(FIXED))]:
                reads+=1
                try:
                    observed=res.read()==FIXED
                except IncompleteRead:
                    incomplete=True
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return {"reads":reads,"observed":observed,"incomplete":incomplete,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_bounded_receipt_length_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
