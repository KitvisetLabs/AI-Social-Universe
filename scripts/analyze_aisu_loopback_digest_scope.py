"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import base64,hashlib
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
FIXED=b'{"authority":false,"status":"hold"}'
def digest(data):
    return "sha-256=:"+base64.b64encode(hashlib.sha256(data).digest()).decode("ascii")+":"
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            full=r["variant"]=="full"
            body=FIXED if full else FIXED[:5]
            cd,rd=digest(body),digest(FIXED)
            if r["variant"]=="swap":
                cd,rd=rd,cd
            if r["variant"]=="mutate":
                body=b"X"+body[1:]
            self.send_response(200 if full else 206)
            self.send_header("Content-Length",str(len(body)))
            self.send_header("Content-Digest",cd)
            self.send_header("Repr-Digest",rd)
            if not full:
                self.send_header("Content-Range","bytes 0-4/35")
            self.end_headers()
            self.wfile.write(body)
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        t=Thread(target=server.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",server.server_port,timeout=2)
        try:
            headers={} if r["variant"]=="full" else {"Range":"bytes=0-4"}
            conn.request("GET","/synthetic-public",headers=headers)
            res=conn.getresponse()
            body=res.read()
            cd=res.getheader("Content-Digest")==digest(body)
            rd=res.getheader("Repr-Digest")==digest(FIXED)
            result={"received":len(body),"content_digest":cd,"repr_claim_match":rd,"full_verified":res.status==200 and cd and rd and body==FIXED,"partial_verified":res.status==206 and cd and rd and body==FIXED[:5] and res.getheader("Content-Range")=="bytes 0-4/35","authority":False}
        finally:
            conn.close()
            t.join(timeout=3)
        assert not t.is_alive()
        return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_digest_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
