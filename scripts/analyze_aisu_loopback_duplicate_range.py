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
            self.send_response(206)
            self.send_header("Content-Length","5")
            for value in r["headers"]:
                self.send_header("Content-Range",value)
            self.end_headers()
            self.wfile.write(FIXED[:5])
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public",headers={"Range":"bytes=0-4"})
            res=conn.getresponse()
            seen=[v for k,v in res.getheaders() if k.lower()=="content-range"]
            ok=seen==["bytes 0-4/35"] and res.status==206
            read_calls=0
            if ok:
                read_calls+=1
                ok=res.read()==FIXED[:5]
            result={"header_count":len(seen),"read_calls":read_calls,"partial_observed":ok,"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_duplicate_range_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
