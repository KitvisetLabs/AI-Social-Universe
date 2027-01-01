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
            second=self.headers.get("Range")=="bytes=15-34"
            start,end=(15,34) if second else (0,19)
            body=FIXED[start:end+1]
            if second and r["variant"]=="conflict":
                body=b"X"+body[1:]
            tag='"fixture-v2"' if second and r["variant"]=="version" else '"fixture-v1"'
            self.send_response(206)
            self.send_header("ETag",tag)
            self.send_header("Content-Range",f"bytes {start}-{end}/{len(FIXED)}")
            self.send_header("Content-Length",str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self,*args):
            pass
    def get(port,range_value):
        conn=HTTPConnection("127.0.0.1",port,timeout=2)
        try:
            conn.request("GET","/synthetic-public",headers={"Range":range_value})
            res=conn.getresponse()
            return res.status,res.getheader("ETag"),res.getheader("Content-Range"),res.read()
        finally:
            conn.close()
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        def run():
            server.handle_request()
            server.handle_request()
        t=Thread(target=run,daemon=True)
        t.start()
        a=get(server.server_port,"bytes=0-19")
        b=get(server.server_port,"bytes=15-34")
        t.join(timeout=3)
        assert not t.is_alive()
        assert a[0]==b[0]==206 and a[2]=="bytes 0-19/35" and b[2]=="bytes 15-34/35"
        assert len(a[3])==len(b[3])==20
        overlap=a[3][15:20]==b[3][:5]
        version=a[1]==b[1]
        return {"covered":35,"overlap_match":overlap,"version_match":version,"synthetic_consistency":overlap and version,"fresh_full_get":False,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_range_overlap_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
