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
            self.server.observed_language=self.headers.get("Accept-Language")
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(FIXED)))
            self.send_header("Vary","Accept-Language")
            if r["response_lang"] is not None:
                self.send_header("Content-Language",r["response_lang"])
            self.end_headers()
            self.wfile.write(FIXED)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public",headers={"Accept-Language":r["request_lang"]})
            res=conn.getresponse()
            lang=res.getheader("Content-Language")
            vary=res.getheader("Vary")=="Accept-Language"
            same=res.status==200 and res.read()==FIXED
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        match=lang=="th" and server.observed_language=="th"
        return {"same_bytes":same,"language_match":match,"vary_match":vary,"observed":match and vary and same,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_language_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
