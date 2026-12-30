"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import gzip
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
ENCODED=gzip.compress(FIXED,mtime=0)
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.server.coding=self.headers.get("Accept-Encoding")
            compressed=self.server.coding=="gzip"
            data=ENCODED if compressed else FIXED
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("Vary","Accept-Encoding")
            self.send_header("Content-Length",str(len(data)))
            if compressed:
                self.send_header("Content-Encoding","gzip")
            self.end_headers()
            self.wfile.write(data)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public",headers={"Accept-Encoding":r["coding"]})
            res=conn.getresponse()
            coding=res.getheader("Content-Encoding")
            raw=res.read()
            decoded=FIXED if coding=="gzip" and raw==ENCODED and gzip.decompress(raw)==FIXED else raw
            raw_equal=raw==FIXED
            decoded_equal=decoded==FIXED
            scope=server.coding=="identity" and coding is None and res.getheader("Vary")=="Accept-Encoding"
            result={"raw_equal":raw_equal,"decoded_equal":decoded_equal,"scope_match":scope,"observed":res.status==200 and raw_equal and scope,"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_coding_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
