"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import base64,hashlib
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
EXPECTED=b'{"authority":false,"status":"hold"}'
OTHER=b'{"status":"hold","authority":false}'
def digest(data):
    return "sha-256=:"+base64.b64encode(hashlib.sha256(data).digest()).decode("ascii")+":"
EXPECTED_DIGEST=digest(EXPECTED)
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            body=EXPECTED if r["variant"]=="expected" else OTHER
            self.send_response(200)
            self.send_header("Content-Length",str(len(body)))
            self.send_header("Content-Digest",digest(body))
            self.send_header("Repr-Digest",digest(body))
            self.end_headers()
            self.wfile.write(body)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-public")
            res=conn.getresponse()
            body=res.read()
            actual_digest=digest(body)
            cd=res.getheader("Content-Digest")==actual_digest
            rd=res.getheader("Repr-Digest")==actual_digest
            expected_digest=actual_digest==EXPECTED_DIGEST
            expected_bytes=body==EXPECTED
            result={"same_length":len(body)==len(EXPECTED),"content_consistent":cd,"repr_consistent":rd,"expected_digest_match":expected_digest,"expected_bytes":expected_bytes,"observed":res.status==200 and cd and rd and expected_digest and expected_bytes,"authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_digest_common_writer_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
