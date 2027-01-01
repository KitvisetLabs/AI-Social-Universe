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
            partial=self.headers.get("If-Range")==TAG and self.headers.get("Range")=="bytes=0-4"
            body=FIXED[:5] if partial else FIXED
            self.send_response(206 if partial else 200)
            self.send_header("ETag",TAG)
            self.send_header("Content-Length",str(len(body)))
            if partial:
                self.send_header("Content-Range","bytes 0-4/35")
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
            conn.request("GET","/synthetic-public",headers={"Range":"bytes=0-4","If-Range":r["tag"]})
            res=conn.getresponse()
            field=res.getheader("Content-Range")
            body=res.read()
            result={"status":res.status,"bytes":len(body),"partial_scope":res.status==206 and field=="bytes 0-4/35" and body==FIXED[:5],"full_bytes":res.status==200 and field is None and body==FIXED,"requests":server.requests,"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_if_range_semantics_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
