"""Owned loopback-only read-only fixture server. Lifecycle is the PREP controller's."""
import hashlib,json,os
from http.server import HTTPServer,BaseHTTPRequestHandler
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
DATA=ROOT/'prototypes/science-platform/foundation/fixtures'
UI=ROOT/'prototypes/science-platform/visual-foundation'
GENERATED=ROOT/'.local/science/r0'
meta=json.loads((GENERATED/'meta.json').read_text())
if meta['source_id']!=os.environ['GENESIS_LIFECYCLE_SOURCE']:raise RuntimeError('Stale recorded report/source')
for name,expected in meta['hashes'].items():
    if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=expected:raise RuntimeError('Stale fixture/viewer bytes')
if hashlib.sha256((GENERATED/'report.json').read_bytes()).hexdigest()!=meta['report_sha256']:raise RuntimeError('Changed recorded report')
if hashlib.sha256((GENERATED/'hardening-report.json').read_bytes()).hexdigest()!=meta['hardening_sha256']:raise RuntimeError('Changed structural/authority report')
identity=dict(instance=os.environ['GENESIS_LIFECYCLE_INSTANCE'],source=os.environ['GENESIS_LIFECYCLE_SOURCE'],config=os.environ['GENESIS_LIFECYCLE_CONFIG'],component='foundation-inspector')
files={'/':UI/'index.html',**{'/'+n:UI/n for n in ['app.mjs','adapter.mjs','style.css']},'/report.json':GENERATED/'report.json','/meta.json':GENERATED/'meta.json'}
catalog=json.loads((DATA/'catalog.json').read_text())
files.update({'/data/'+n:DATA/n for n in ['catalog.json']+catalog['files']})
files['/data/extensions/s09-effect-context-v2.json']=DATA/'extensions/s09-effect-context-v2.json'
files['/data/extensions/s10-missing-entity-v2.json']=DATA/'extensions/s10-missing-entity-v2.json'
files['/hardening-report.json']=GENERATED/'hardening-report.json'
# Serve the validated immutable bytes, never a later edit under an old source ID.
payloads={route:(p.read_bytes(),{'.json':'application/json','.mjs':'text/javascript','.css':'text/css','.html':'text/html'}[p.suffix]) for route,p in files.items()}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/favicon.ico':
            self.send_response(204);self.send_header('Cache-Control','no-store');self.end_headers();return
        if self.path in ['/health','/identity']:
            body=json.dumps({'status':'ok'} if self.path=='/health' else identity).encode();mime='application/json'
        elif self.path in payloads:
            body,mime=payloads[self.path]
        else:self.send_error(404);return
        self.send_response(200);self.send_header('Content-Type',mime+'; charset=utf-8');self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'");self.end_headers();self.wfile.write(body)
HTTPServer(('127.0.0.1',int(os.environ['GENESIS_PORT'])),Handler).serve_forever()
