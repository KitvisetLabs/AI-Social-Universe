"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from http.client import HTTPConnection
from threading import Thread
from urllib.parse import urlsplit
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.server.hits+=1
            self.send_response(302)
            for loc in self.server.locations:
                self.send_header("Location",loc)
            self.end_headers()
        def log_message(self,*args):
            pass
    with HTTPServer(("127.0.0.1",0),Handler) as a, HTTPServer(("127.0.0.1",0),Handler) as b:
        a.hits=b.hits=0
        a.locations=[f"http://127.0.0.1:{(a if q=='same' else b).server_port}/next" for q in r["locations"]]
        t=Thread(target=a.handle_request,daemon=True)
        t.start()
        conn=HTTPConnection("127.0.0.1",a.server_port,timeout=2)
        try:
            conn.request("GET","/synthetic-start")
            res=conn.getresponse()
            locations=[v for k,v in res.getheaders() if k.lower()=="location"]
            res.read()
        finally:
            conn.close()
            t.join(timeout=3)
        eligible=False
        if len(locations)==1:
            loc=urlsplit(locations[0])
            eligible=(loc.scheme,loc.hostname,loc.port)==("http","127.0.0.1",a.server_port)
        assert a.hits==1 and b.hits==0 and not t.is_alive()
        return {"fields":len(locations),"eligible":eligible,"followups":a.hits+b.hits-1,"authority":False}
def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_redirect_header_ambiguity_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
