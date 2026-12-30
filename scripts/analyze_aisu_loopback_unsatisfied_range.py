"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
TAG='"fixture-v1"'
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.server.requests+=1
            valid=self.headers.get("Range")=="bytes=34-34"
            body=FIXED[-1:] if valid else b""
            self.send_response(206 if valid else 416)
            self.send_header("ETag",TAG)
            self.send_header("Content-Range","bytes 34-34/35" if valid else "bytes */35")
            self.send_header("Content-Length",str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        server.requests=0
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public",headers={"Range":r["range"]})
            res=conn.getresponse()
            field=res.getheader("Content-Range")
            total=int(field.rsplit("/",1)[1])
            validator=res.getheader("ETag")==TAG
            body=res.read()
            result={"status":res.status,"declared_total":total,"validator":validator,"received":len(body),"partial_observed":res.status==206 and field=="bytes 34-34/35" and body==FIXED[-1:] and validator,"requests":server.requests,"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_unsatisfied_range_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
