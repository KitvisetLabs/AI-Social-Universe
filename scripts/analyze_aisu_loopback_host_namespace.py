"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            body=self.server.marker
            self.send_response(200)
            self.send_header("Content-Length",str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as a, HTTPServer(("127.0.0.1",0),Handler) as b:
        a.marker=b"synthetic-host-a"
        b.marker=b"synthetic-host-b"
        target=a if r["target"]=="a" else b
        expected=("http","127.0.0.1",a.server_port)
        observed=("http","127.0.0.1",target.server_port)
        thread=Thread(target=target.handle_request,daemon=True)
        thread.start()
        conn=HTTPConnection("127.0.0.1",target.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public")
            res=conn.getresponse()
            body=res.read()
        finally:
            conn.close()
            thread.join(timeout=3)
        assert not thread.is_alive()
        origin_match=expected==observed
        body_match=body==a.marker and res.status==200
        return {"origin_match":origin_match,"body_match":body_match,"observed":origin_match and body_match,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_host_namespace_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
