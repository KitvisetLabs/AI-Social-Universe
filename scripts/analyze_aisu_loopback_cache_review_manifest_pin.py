"""Original offline evidence fixture; no operational claim."""
import json
from pathlib import Path
import tempfile,hashlib,threading,http.client
from http.server import HTTPServer,BaseHTTPRequestHandler
OBS=b"receiver-observation-v1"
BODY=b'{"state":"neutral"}'
EXPECTED=hashlib.sha256(OBS).hexdigest()
LIMIT=256
SPEC={"revision":"review-v1","source":"receiver-fixture","digest":EXPECTED}
ARCHIVE_BYTES=json.dumps(SPEC).encode("utf-8")
ARCHIVE_DIGEST=hashlib.sha256(ARCHIVE_BYTES).hexdigest()
FROZEN_MANIFEST=json.dumps({"digest":ARCHIVE_DIGEST}).encode("utf-8")
FROZEN_MANIFEST_DIGEST=hashlib.sha256(FROZEN_MANIFEST).hexdigest()
def strict_pairs(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError("duplicate")
        result[k]=v
    return result
def matches(path,spec):
    try:
        with path.open("rb") as f:
            data=f.read(LIMIT+1)
        return len(data)<=LIMIT and json.loads(data.decode("utf-8"),object_pairs_hook=strict_pairs)==spec
    except (ValueError,UnicodeError,OSError): return False
def evaluate(r):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Length",str(len(BODY)))
            self.send_header("Age","8")
            self.send_header("Cache-Control","max-age=10")
            self.end_headers()
            self.wfile.write(BODY)
    spec=SPEC
    typ=r["variant"]
    raw=ARCHIVE_BYTES
    if typ in ("co-rewrite","receipt-only"): raw=raw+b" "
    manifest=FROZEN_MANIFEST
    if typ=="co-rewrite": manifest=json.dumps({"digest":hashlib.sha256(raw).hexdigest()}).encode("utf-8")
    elif typ=="manifest-only": manifest=manifest+b" "
    with tempfile.TemporaryDirectory() as tmp:
        obs=Path(tmp)/"obs"
        rec=Path(tmp)/"review.json"
        mf=Path(tmp)/"manifest.json"
        if typ!="missing-manifest": mf.write_bytes(manifest)
        obs.write_bytes(OBS)
        if typ!="missing": rec.write_bytes(raw)
        om=hashlib.sha256(obs.read_bytes()).hexdigest()==EXPECTED
        rm=matches(rec,spec)
        try:
            with rec.open("rb") as f: data=f.read(LIMIT+1)
            bm=len(data)<=LIMIT and hashlib.sha256(data).hexdigest()==ARCHIVE_DIGEST
        except OSError: bm=False
        try:
            with mf.open("rb") as f: mb=f.read(LIMIT+1)
            mm=len(mb)<=LIMIT and hashlib.sha256(mb).hexdigest()==FROZEN_MANIFEST_DIGEST
            pair=len(mb)<=LIMIT and len(data)<=LIMIT and json.loads(mb)["digest"]==hashlib.sha256(data).hexdigest()
        except (OSError,ValueError,KeyError): mm=False; pair=False
        with HTTPServer(("127.0.0.1",0),Handler) as server:
            t=threading.Thread(target=server.handle_request,daemon=True)
            t.start()
            c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
            try:
                c.request("GET","/neutral")
                res=c.getresponse()
                upper=int(res.getheader("Age"))+1
                same=res.status==200 and res.read()==BODY
                return dict(http_match=same,upper_age=upper,obs_match=om,semantic_match=rm,byte_match=bm,manifest_match=mm,pair_match=pair,fixture_match=same and upper<10 and om and rm and bm and mm and pair,authority=False)
            finally:
                c.close()
                t.join(timeout=3)


def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_review_manifest_pin_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
