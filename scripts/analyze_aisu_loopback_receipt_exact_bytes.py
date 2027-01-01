"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
def evaluate(r):
    body={"exact":FIXED,"reordered":b'{"status":"hold","authority":false}',"changed":FIXED.replace(b"hold",b"open"),"invalid_utf8":FIXED[:-2]+bytes([255])+FIXED[-1:]}[r["mode"]]
    assert len(body)==len(FIXED)
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(body)))
            self.end_headers()
            self.wfile.write(body)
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
            metadata=res.status==200 and res.getheader("Content-Type")=="application/json" and res.getheader("Content-Length")==str(len(FIXED))
            if metadata:
                reads+=1
                observed=res.read()==FIXED
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return {"metadata":metadata,"reads":reads,"observed":observed,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_receipt_exact_bytes_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
