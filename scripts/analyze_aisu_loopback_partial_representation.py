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
            partial=self.headers.get("Range")=="bytes=0-4"
            body=FIXED[:5] if partial else FIXED
            self.send_response(206 if partial else 200)
            self.send_header("ETag",TAG)
            self.send_header("Content-Type","application/json")
            self.send_header("Content-Length",str(len(body)))
            if partial:
                self.send_header("Content-Range",f"bytes 0-4/{len(FIXED)}")
            self.end_headers()
            self.wfile.write(body)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            headers={} if r["range"] is None else {"Range":r["range"]}
            conn.request("GET","/synthetic-public?scope=review",headers=headers)
            res=conn.getresponse()
            valid=res.getheader("ETag")==TAG
            body=res.read()
            result={"status":res.status,"validator":valid,"bytes":len(body),"complete":res.status==200 and valid and body==FIXED,"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_partial_representation_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
