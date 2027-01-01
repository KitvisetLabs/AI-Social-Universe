"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread,Event
FIXED=b'{"authority":false,"status":"hold"}'
def evaluate(r):
    release=Event()
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.server.requests+=1
            self.send_response(206)
            self.send_header("Content-Length","5")
            self.send_header("Content-Range","bytes 0-4/35")
            self.end_headers()
            if r["delay"]:
                release.wait(3)
                return
            self.wfile.write(FIXED[:5])
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        server.requests=0
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public",headers={"Range":"bytes=0-4"})
            res=conn.getresponse()
            metadata=res.status==206 and res.getheader("Content-Range")=="bytes 0-4/35"
            timed=False
            try:
                body=res.read()
            except TimeoutError:
                timed=True
                body=b""
        finally:
            release.set()
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return {"metadata":metadata,"timeout":timed,"received":len(body),"partial_observed":metadata and not timed and body==FIXED[:5],"requests":server.requests,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_range_read_timeout_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
