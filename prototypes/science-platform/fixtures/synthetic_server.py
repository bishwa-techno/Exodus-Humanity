"""Finite local registration fixture. No science and no worker subprocesses."""
import http.server,json,os,signal,sys,threading
if '--fail-start' in sys.argv:raise SystemExit(7)
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/synthetic-view':body=b'<h1>PREP synthetic registration fixture</h1><p>Not scientific data or the Science Test Bench.</p>';mime='text/html'
        elif self.path=='/health':body=b'{"status":"ok","synthetic":true}';mime='application/json'
        elif self.path=='/identity':body=json.dumps({'instance':os.environ['GENESIS_LIFECYCLE_INSTANCE'],'source':os.environ['GENESIS_LIFECYCLE_SOURCE'],'config':os.environ['GENESIS_LIFECYCLE_CONFIG'],'component':'synthetic-registration'}).encode();mime='application/json'
        else:self.send_error(404);return
        self.send_response(200);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
    def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',int(os.environ['GENESIS_PORT'])),Handler);server.daemon_threads=True
signal.signal(signal.SIGTERM,lambda *_:threading.Thread(target=server.shutdown,daemon=True).start())
server.serve_forever(poll_interval=.1);server.server_close()
