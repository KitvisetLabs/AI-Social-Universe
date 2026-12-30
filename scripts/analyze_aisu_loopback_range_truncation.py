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
            self.send_response(206)
            self.send_header("Content-Length","5")
            self.send_header("Content-Range","bytes 0-4/35")
            self.end_headers()
            body=FIXED[:5]
            if r["variant"]=="short":
                body=body[:3]
            if r["variant"]=="changed":
                body=b"X"+body[1:]
            self.wfile.write(body)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public",headers={"Range":"bytes=0-4"})
            res=conn.getresponse()
            metadata=res.status==206 and res.getheader("Content-Range")=="bytes 0-4/35" and res.getheader("Content-Length")=="5"
            truncated=False
            try:
                body=res.read()
            except IncompleteRead as e:
                body=e.partial
                truncated=True
            result={"metadata":metadata,"received":len(body),"truncated":truncated,"partial_observed":metadata and not truncated and body==FIXED[:5],"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_range_truncation_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
