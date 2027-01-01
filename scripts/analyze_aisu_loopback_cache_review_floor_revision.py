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
ARCHIVE_SCOPE={"revision":"archive-v1","purpose":"neutral-review","source":"receiver-fixture","challenge":"toy-A","digest":ARCHIVE_DIGEST}
FROZEN_MANIFEST=json.dumps(ARCHIVE_SCOPE).encode("utf-8")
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
    manifest=FROZEN_MANIFEST
    expected_challenge=r["expected"]
    expected_state={"revision":"state-v2","challenge":expected_challenge,"consumed":False}
    state=dict(expected_state)
    if typ=="stale-state": state["revision"]="state-v1"
    elif typ=="other-state": state["challenge"]="toy-B"
    elif typ=="consumed-state": state["consumed"]=True
    if typ=="relabel": manifest=json.dumps(dict(ARCHIVE_SCOPE,challenge=expected_challenge)).encode("utf-8")
    elif typ=="missing-challenge": manifest=json.dumps({k:v for k,v in ARCHIVE_SCOPE.items() if k!="challenge"}).encode("utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        obs=Path(tmp)/"obs"
        rec=Path(tmp)/"review.json"
        mf=Path(tmp)/"manifest.json"
        sf=Path(tmp)/"state.json"
        wf=Path(tmp)/"witness.json"
        ff=Path(tmp)/"floor.json"
        floor_record={"version":"floor-v1","source":"observer-fixture","tick":20,"epoch":2}
        typf=r["floor_variant"]
        if typf=="old-version": floor_record["version"]="floor-v0"
        elif typf=="wrong-source": floor_record["source"]="other"
        elif typf=="stale": floor_record["tick"]=18
        elif typf=="future": floor_record["tick"]=21
        elif typf=="bool-tick": floor_record["tick"]=True
        elif typf=="newer-epoch": floor_record["epoch"]=3
        expected_rev=r["expected_revision"]
        if typf=="v2": floor_record["version"]="floor-v2"
        refs={"floor-v1":b'{"version": "floor-v1", "source": "observer-fixture", "tick": 20, "epoch": 2}',"floor-v2":b'{"version": "floor-v2", "source": "observer-fixture", "tick": 20, "epoch": 2}'}
        ref_bytes=refs[expected_rev]
        ref_digest=hashlib.sha256(ref_bytes).hexdigest()
        raw_floor=json.dumps(floor_record).encode("utf-8")
        if typf=="pretty": raw_floor=json.dumps(floor_record,indent=2).encode("utf-8")
        elif typf=="reordered": raw_floor=json.dumps(dict(reversed(list(floor_record.items())))).encode("utf-8")
        elif typf=="padding": raw_floor=raw_floor+b" "
        elif typf=="within-window": raw_floor=json.dumps(dict(floor_record,tick=19)).encode("utf-8")
        if typf!="missing": ff.write_bytes(raw_floor)
        floor=None; floor_scope=False; floor_bytes=False
        try:
            with ff.open("rb") as f: fb=f.read(LIMIT+1)
            floor_bytes=len(fb)<=LIMIT and hashlib.sha256(fb).hexdigest()==ref_digest
            fr=json.loads(fb.decode("utf-8"),object_pairs_hook=strict_pairs)
            floor_scope=(len(fb)<=LIMIT and set(fr)=={"version","source","tick","epoch"} and fr["version"]==expected_rev and fr["source"]=="observer-fixture" and type(fr["tick"]) is int and 19<=fr["tick"]<=20 and type(fr["epoch"]) is int)
            if floor_scope: floor=fr["epoch"]
        except (OSError,ValueError,KeyError): pass
        wf.write_text(json.dumps({"epoch":2}),encoding="utf-8")
        before_w=wf.read_bytes()
        if typ!="missing-state": sf.write_text(json.dumps(state),encoding="utf-8")
        try:
            with sf.open("rb") as f: sb=f.read(LIMIT+1)
            sm=len(sb)<=LIMIT and json.loads(sb.decode("utf-8"),object_pairs_hook=strict_pairs)==expected_state
        except (OSError,ValueError): sm=False
        if typ!="missing-manifest": mf.write_bytes(manifest)
        obs.write_bytes(OBS)
        rec.write_bytes(raw)
        om=hashlib.sha256(obs.read_bytes()).hexdigest()==EXPECTED
        rm=matches(rec,spec)
        try:
            with rec.open("rb") as f: data=f.read(LIMIT+1)
            bm=len(data)<=LIMIT and hashlib.sha256(data).hexdigest()==ARCHIVE_DIGEST
        except OSError: bm=False
        mm=False; pair=False; ms=False; ch=False
        try:
            with mf.open("rb") as f: mb=f.read(LIMIT+1)
            mm=len(mb)<=LIMIT and hashlib.sha256(mb).hexdigest()==FROZEN_MANIFEST_DIGEST
            pair=len(mb)<=LIMIT and len(data)<=LIMIT and json.loads(mb)["digest"]==hashlib.sha256(data).hexdigest()
            parsed=json.loads(mb.decode("utf-8"),object_pairs_hook=strict_pairs)
            ms=parsed==ARCHIVE_SCOPE
            ch=parsed.get("challenge")==expected_challenge and expected_challenge not in r["consumed"]
        except (OSError,ValueError,KeyError): ms=False
        if typ=="missing-manifest": mm=False; pair=False
        with HTTPServer(("127.0.0.1",0),Handler) as server:
            t=threading.Thread(target=server.handle_request,daemon=True)
            t.start()
            c=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=3)
            try:
                c.request("GET","/neutral")
                res=c.getresponse()
                upper=int(res.getheader("Age"))+1
                same=res.status==200 and res.read()==BODY
                if typ=="restore":
                    sf.write_text(json.dumps(dict(expected_state,revision="state-v3",consumed=True)),encoding="utf-8")
                    wf.write_text(json.dumps({"epoch":3}),encoding="utf-8")
                    sf.write_bytes(sb)
                elif typ=="co-restore":
                    sf.write_text(json.dumps(dict(expected_state,revision="state-v3",consumed=True)),encoding="utf-8")
                    wf.write_text(json.dumps({"epoch":3}),encoding="utf-8")
                    sf.write_bytes(sb)
                    wf.write_bytes(before_w)
                elif typ=="missing-witness": wf.unlink()
                elif typ=="advance": sf.write_text(json.dumps(dict(expected_state,revision="state-v3",consumed=True)),encoding="utf-8")
                elif typ=="delete-after": sf.unlink()
                elif typ=="rewrite-equivalent": sf.write_text(json.dumps(expected_state,indent=2),encoding="utf-8")
                try:
                    with sf.open("rb") as f: after=f.read(LIMIT+1)
                    reread=len(after)<=LIMIT and after==sb
                except (OSError,UnboundLocalError): reread=False
                floor_match=False
                try:
                    with wf.open("rb") as f: wb=f.read(LIMIT+1)
                    we=json.loads(wb.decode("utf-8"),object_pairs_hook=strict_pairs)["epoch"]
                    witness=len(wb)<=LIMIT and wb==before_w and we==2
                    # floor comes from bounded, independently scoped fixture file
                    floor_match=len(wb)<=LIMIT and type(we) is int and type(floor) is int and we>=floor
                except (OSError,ValueError,KeyError): witness=False
                return dict(http_match=same,upper_age=upper,obs_match=om,semantic_match=rm,byte_match=bm,manifest_match=mm,pair_match=pair,scope_match=ms,challenge_match=ch,state_match=sm,reread_match=reread,witness_match=witness,floor_scope=floor_scope,floor_match=floor_match,floor_bytes=floor_bytes,fixture_match=same and upper<10 and om and rm and bm and mm and pair and ms and ch and sm and reread and witness and floor_match and floor_bytes,authority=False)
            finally:
                c.close()
                t.join(timeout=3)











def cases():
    return json.loads((Path(__file__).resolve().parents[1] / "research/architecture/aisu_loopback_cache_review_floor_revision_fixture.json").read_text(encoding="utf-8"))["cases"]
if __name__=="__main__":
    for row in cases():
        result=evaluate(row)
        assert result==row["expect"], (row["id"],result)
        print(row["id"],result)
