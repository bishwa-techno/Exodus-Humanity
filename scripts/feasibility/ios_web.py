"""Opt-in bounded Safari/PWA server. No firewall, trust or tunnel changes."""
import argparse
import hashlib
import http.server
import ipaddress
import json
import re
from pathlib import Path
import shutil
import ssl
import subprocess
import threading
import urllib.parse
import urllib.request
import uuid
import browser_visual
from run import ROOT

LOCAL=ROOT/'.local/ios-visual'
PWA=ROOT/'prototypes/rendering/ios-web'


def prepare():
    browser_visual.build()
    source=browser_visual.LOCAL/'dist'
    build_id=json.loads((source/'build.json').read_text())['build_id']
    # PWA code also participates in identity, not only the renderer bundle.
    digest=hashlib.sha256(build_id.encode())
    for p in sorted(PWA.glob('*')):
        if p.is_file():digest.update(p.name.encode());digest.update(p.read_bytes())
    build_id=digest.hexdigest()[:20]
    site=LOCAL/'builds'/build_id/'site';site.mkdir(parents=True,exist_ok=True)
    shutil.copytree(source,site/'poc',dirs_exist_ok=True)
    (site/'poc/build.json').write_text(json.dumps({'build_id':build_id,'typecheck':False}))
    shutil.copytree(PWA,site/'pwa',dirs_exist_ok=True,ignore=shutil.ignore_patterns('README.md'))
    html=(source/'index.html').read_text(encoding='utf-8')
    html=re.sub(r'(<meta name="genesis-build-id" content=")[^"]*',lambda m:m.group(1)+build_id,html)
    (site/'poc/index.html').write_text(html,encoding='utf-8')
    html=html.replace('<title>','<link rel="manifest" href="/pwa/manifest.webmanifest"><link rel="apple-touch-icon" href="/pwa/icon-192.png"><meta name="apple-mobile-web-app-capable" content="yes"><title>')
    html=html.replace('</html>','<script type="module" src="/pwa/install.mjs"></script></html>')
    (site/'pwa/index.html').write_text(html,encoding='utf-8')
    (site/'index.html').write_text('<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><title>Genesis Apple visual tests</title><style>body{font:18px system-ui;background:#071321;color:white;padding:24px}a{display:block;color:#8ef;padding:16px}</style><h1>Genesis 01D</h1><p>Build '+build_id+'</p><a href="/poc/?mode=js">Safari JS WebGPU</a><a href="/poc/?mode=wasm">Safari Rust/WASM</a><a href="/pwa/?mode=js">PWA JS: Share, Add to Home Screen</a><a href="/pwa/?mode=wasm">PWA WASM</a><p>Open scene diagnostics. Export JSON even on failure. Reset before measurement. No authoritative science runs offline.</p>',encoding='utf-8')
    urls=['/'+f.relative_to(site).as_posix() for f in sorted(site.rglob('*')) if f.is_file() and f.name!='sw.js']
    worker=(PWA/'sw.js').read_text().replace('__CACHE__',json.dumps('genesis01d-'+build_id)).replace('__ASSETS__',json.dumps(urls))
    (site/'pwa/sw.js').write_text(worker,encoding='utf-8')
    artifact={'build_id':build_id,'source_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'typecheck':False,'sha256':{p.relative_to(site).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(site.rglob('*')) if p.is_file()}}
    (LOCAL/'latest.json').write_text(json.dumps({'build_id':build_id,'site':str(site)}))
    (site.parent/'artifact.json').write_text(json.dumps(artifact,indent=2)+'\n')
    return site,artifact


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args):pass  # No private client addresses or network logs.
    def do_GET(self):
        path=urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
        if path.endswith('/'):path+='index.html'
        relative=path.lstrip('/')
        if relative not in self.server.allowed:self.send_error(404);return
        target=self.server.site/relative;body=target.read_bytes()
        types={'.js':'application/javascript','.mjs':'application/javascript','.wasm':'application/wasm','.html':'text/html; charset=utf-8','.css':'text/css','.json':'application/json','.webmanifest':'application/manifest+json','.png':'image/png'}
        self.send_response(200);self.send_header('Content-Type',types.get(target.suffix,'application/octet-stream'));self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-cache');self.send_header('X-Content-Type-Options','nosniff');self.end_headers();self.wfile.write(body)
    def do_POST(self):
        if self.client_address[0] not in ['127.0.0.1',self.server.server_address[0]] or self.path!='/__stop' or self.headers.get('X-Genesis-Token')!=self.server.token:self.send_error(403);return
        self.send_response(200);self.end_headers();self.server.stopped.set()


class TLSHTTPServer(http.server.ThreadingHTTPServer):
    def get_request(self):
        connection,address=super().get_request();connection.settimeout(10)
        try:return self.context.wrap_socket(connection,server_side=True),address
        except Exception:connection.close();raise
    def handle_error(self,request,client_address):
        # Do not log private peer addresses; clients receive their transport error.
        pass


def serve(site,bind,port,cert,key,minutes,loopback_http=False):
    ip=ipaddress.ip_address(bind)
    if ip.version!=4 or ip.is_unspecified or not (ip.is_loopback or ip.is_private):raise ValueError('Use a loopback/private LAN IPv4 address')
    if not loopback_http and not (cert and key):raise ValueError('HTTPS certificate/key required')
    if loopback_http and not ip.is_loopback:raise ValueError('HTTP self-check is loopback-only')
    server_type=http.server.ThreadingHTTPServer if loopback_http else TLSHTTPServer
    with server_type((bind,port),Handler) as server:
        server.daemon_threads=True;server.site=site;server.allowed={p.relative_to(site).as_posix() for p in site.rglob('*') if p.is_file()};server.stopped=threading.Event();server.token=uuid.uuid4().hex
        if not loopback_http:
            context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);context.minimum_version=ssl.TLSVersion.TLSv1_2;context.load_cert_chain(cert,key);server.context=context
        LOCAL.mkdir(parents=True,exist_ok=True);state=LOCAL/'session.json'
        if state.exists():raise ValueError('Session record exists; use --stop or review stale state; no overwrite')
        state.write_text(json.dumps({'bind':bind,'port':server.server_port,'token':server.token,'https':not loopback_http}))
        print(f'PRIVATE TEST URL: {"http" if loopback_http else "https"}://{bind}:{server.server_port}/',flush=True)
        stop_file=LOCAL/('stop-'+server.token+'.request')
        print(f'Expires after {minutes} minutes. Ctrl+C or ios-web-stop.bat stops it.',flush=True)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        try:
            for _ in range(minutes*60*5):
                if server.stopped.wait(.2) or stop_file.exists():break
        except KeyboardInterrupt:pass
        finally:server.shutdown();state.unlink(missing_ok=True);stop_file.unlink(missing_ok=True)


def stop():
    state=LOCAL/'session.json'
    if not state.exists():print('No recorded iOS test server.');return
    data=json.loads(state.read_text());token=data.get('token','')
    if len(token)!=32 or any(c not in '0123456789abcdef' for c in token):raise ValueError('Invalid local session token')
    # Local-file control avoids TLS inspection/proxy problems; no PID termination.
    (LOCAL/('stop-'+token+'.request')).write_text('stop')
    print('Local graceful stop requested. No unrelated processes selected.')


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--prepare',action='store_true');p.add_argument('--serve',action='store_true');p.add_argument('--stop',action='store_true');p.add_argument('--bind',default='127.0.0.1');p.add_argument('--port',type=int,default=8443);p.add_argument('--cert',type=Path);p.add_argument('--key',type=Path);p.add_argument('--ca',type=Path);p.add_argument('--allow-lan',action='store_true');p.add_argument('--minutes',type=int,default=60);a=p.parse_args()
    if a.stop:stop();return
    if a.serve:
        if not 1<=a.minutes<=60:raise ValueError('Duration must be 1-60 minutes within the approved experiment')
        if not ipaddress.ip_address(a.bind).is_loopback and not a.allow_lan:raise ValueError('LAN exposure requires explicit --allow-lan and approved network/trust setup')
        if not a.cert or not a.key:raise ValueError('Provide approved HTTPS --cert and --key; no insecure device HTTP fallback')
        site=Path(json.loads((LOCAL/'latest.json').read_text())['site']).resolve()
        if not site.is_relative_to((LOCAL/'builds').resolve()):raise ValueError('Site must remain in generated iOS build directory')
        if a.ca:shutil.copyfile(a.ca,LOCAL/'stop-ca.pem')
        serve(site,a.bind,a.port,a.cert,a.key,a.minutes)
    else:
        _,artifact=prepare();print('Prepared build:',artifact['build_id']);print('No device listener started; approved trusted HTTPS is still required.')


if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as e:raise SystemExit('BLOCKED: '+str(e))
