"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import hashlib, base64, http.client, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
BODY=b'{"state":"neutral"}'
EXPECTED_LOCATION="/versions/one"
def digest(body):
    return "sha-256=:"+base64.b64encode(hashlib.sha256(body).digest()).decode("ascii")+":"
def evaluate(r):
    requests=[]
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            requests.append(self.path)
            self.send_response(200)
            self.send_header("Content-Length",str(len(BODY)))
            self.send_header("Content-Digest",digest(BODY))
            for loc in r["locations"]: self.send_header("Content-Location",loc)
            self.end_headers()
            self.wfile.write(BODY)
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        thread=threading.Thread(target=server.handle_request,daemon=True)
        thread.start()
        conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
        try:
            conn.request("GET","/neutral")
            response=conn.getresponse()
            locations=[v for k,v in response.getheaders() if k.lower()=="content-location"]
            header=response.getheader("Content-Digest")
            body=response.read()
            d=header==digest(body)
            bm=body==BODY
            lm=locations==[EXPECTED_LOCATION]
            result=dict(digest_match=d,bytes_match=bm,location_match=lm,eligible=response.status==200 and d and bm and lm,requests=len(requests),authority=False)
        finally:
            conn.close()
            thread.join(timeout=3)
    return result
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_content_location_scope_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
