"""Build current POC and open an interactive browser; no automated tests.

Uses existing Vite/React versions in an isolated ignored runtime. TypeScript,
Playwright and browser downloads are excluded. No AV or system changes.
"""
import argparse
import functools
import hashlib
import http.server
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading
import urllib.request
import uuid
import webbrowser

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / 'prototypes/rendering/web'
LOCAL = ROOT / '.local/browser-visual'
HOME = '''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Genesis visual testing</title><style>
body{margin:0;background:#071321;color:#dbe9f4;font:18px system-ui}
main{max-width:860px;margin:8vh auto;padding:32px}h1{font-size:36px}
a{display:inline-block;background:#16586c;color:white;padding:20px;margin:10px 10px 10px 0;border-radius:8px;text-decoration:none}
p,li{line-height:1.6}small{color:#9fbaca}</style><main>
<h1>Genesis · visual testing</h1><p>The current source has been built. Choose a scene to open an interactive, full-window rendering POC.</p>
<a href="/poc/?mode=js">Open JS WebGPU scene</a>
<a href="/poc/?mode=wasm">Open Rust/WASM scene</a>
<ul><li>Drag to orbit; scroll or pinch to zoom.</li>
<li>Change quality and resize the browser to inspect rendering.</li>
<li>Export JSON to save observations. Reload after simulating device loss.</li></ul>
<p>Keep the launcher console open. Press Ctrl+C there to stop the local server.</p>
<button onclick="fetch('/__stop',{method:'POST',headers:{'X-Genesis-Token':'__TOKEN__'}}).then(r=>{if(r.ok)this.textContent='Server stopped; you can close this tab';else this.textContent='Stop failed; use browser-stop.bat'})" style="padding:14px;font:inherit">Stop visual server</button>
<small>Illustrative scene only. Requires a WebGPU-capable browser. No automated tests run here; callback cadence is not displayed-frame timing. This visual build does not perform TypeScript typechecking.</small>
</main></html>'''


def command(args, cwd, env):
    print('\n> ' + subprocess.list2cmdline(list(map(str, args))), flush=True)
    subprocess.run(list(map(str, args)), cwd=cwd, env=env, check=True)


def build():
    npm = shutil.which('npm.cmd' if os.name == 'nt' else 'npm')
    wasm_pack = shutil.which('wasm-pack')
    if not npm or not shutil.which('node') or not wasm_pack:
        raise RuntimeError('Existing Node/npm and wasm-pack are required on PATH.')
    LOCAL.mkdir(parents=True, exist_ok=True)
    source_lock = json.loads((WEB / 'package-lock.json').read_text(encoding='utf-8'))
    dependencies = {name: source_lock['packages']['node_modules/' + name]['version']
                    for name in ('vite', 'react', 'react-dom')}
    package = {'name': 'genesis-isolated-visual-runtime', 'version': '0.0.0',
               'private': True, 'type': 'module', 'dependencies': dependencies}
    manifest = LOCAL / 'package.json'
    text = json.dumps(package, indent=2) + '\n'
    if not manifest.exists() or manifest.read_text() != text:
        manifest.write_text(text, encoding='utf-8')
    env = os.environ.copy()
    env.update({'NODE_OPTIONS': '--use-system-ca',
                'npm_config_cache': str(ROOT / '.local/npm-cache-visual'),
                'RUSTUP_TOOLCHAIN': 'stable', 'CARGO_NET_OFFLINE': 'true',
                'CARGO_TARGET_DIR': str(ROOT / '.local/target-wasm')})
    vite = LOCAL / 'node_modules/vite/bin/vite.js'
    lock = LOCAL / 'package-lock.json'
    if not vite.exists() or not lock.exists():
        print('Preparing isolated Vite/React tools. First run needs package-registry access.\n'
              'TypeScript/Playwright are excluded; quarantine and antivirus remain unchanged.', flush=True)
        command([npm, 'install', '--ignore-scripts', '--omit=dev', '--no-audit', '--no-fund'], LOCAL, env)
    installed = json.loads(lock.read_text(encoding='utf-8'))
    if any(key.endswith('/typescript') for key in installed['packages']):
        raise RuntimeError('Unexpected TypeScript dependency in isolated runtime; stopping.')
    for name in dependencies:
        key = 'node_modules/' + name
        expected = source_lock['packages'][key]
        actual = installed['packages'].get(key, {})
        if actual.get('version') != expected['version'] or actual.get('integrity') != expected['integrity']:
            raise RuntimeError('Runtime package differs from repository lock: ' + name)
    print('\n[1/3] Building current Rust/WASM scene using cached tools...', flush=True)
    command([wasm_pack, 'build', '--mode', 'no-install', '--target', 'web', '--release',
             '--no-opt', '--out-dir', '../web/src/wasm', '--', '--locked'],
            ROOT / 'prototypes/rendering/core', env)
    modules = LOCAL / 'node_modules'
    aliases = {name: (modules / path).as_posix() for name, path in {
        'react/jsx-runtime': 'react/jsx-runtime.js',
        'react/jsx-dev-runtime': 'react/jsx-dev-runtime.js',
        'react-dom/client': 'react-dom/client.js',
        'react-dom': 'react-dom/index.js', 'react': 'react/index.js'}.items()}
    config = LOCAL / 'vite.config.mjs'
    config.write_text('export default ' + json.dumps({
        'root': WEB.as_posix(), 'base': '/poc/',
        'resolve': {'alias': aliases},
        'build': {'outDir': (LOCAL / 'dist').as_posix(), 'emptyOutDir': True}
    }) + ';\n', encoding='utf-8')
    print('\n[2/3] Building the current interactive web POC...', flush=True)
    command([shutil.which('node'), vite, 'build', '--config', config], ROOT, env)
    digest = hashlib.sha256()
    for artifact in sorted((LOCAL / 'dist').rglob('*')):
        if artifact.is_file() and artifact.name != 'build.json':
            digest.update(artifact.relative_to(LOCAL / 'dist').as_posix().encode())
            digest.update(artifact.read_bytes())
    build_id = digest.hexdigest()[:20]
    index = LOCAL / 'dist/index.html'
    index.write_text(index.read_text(encoding='utf-8').replace('<title>', '<meta name="genesis-build-id" content="'+build_id+'"><title>'), encoding='utf-8')
    (LOCAL / 'dist/build.json').write_text(json.dumps({'build_id': build_id, 'typecheck': False}) + '\n')
    (LOCAL / 'last-build.json').write_text(json.dumps({
        'source': str(WEB.relative_to(ROOT)), 'runtime_dependencies': dependencies,
        'typescript_typecheck': False,
        'source_sha256': hashlib.sha256((WEB / 'src/main.tsx').read_bytes()).hexdigest()
    }, indent=2) + '\n')


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path != '/__stop' or self.headers.get('X-Genesis-Token') != self.server.stop_token:
            self.send_error(403)
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'Stopping visual server')
        self.server.stop_requested.set()

    def do_GET(self):
        if self.path == '/favicon.ico':
            self.send_response(204)
            self.end_headers()
            return
        if self.path.split('?', 1)[0] == '/':
            body = HOME.replace('__TOKEN__', self.server.stop_token).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if not self.path.startswith('/poc/'):
            self.send_error(404)
            return
        self.path = self.path[len('/poc'):]
        super().do_GET()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


def stop_sessions():
    stopped = 0
    for path in (LOCAL / 'sessions').glob('*.json'):
        try:
            session = json.loads(path.read_text())
            port = int(session['port'])
            if not 1 <= port <= 65535:
                raise ValueError('Invalid port')
            request = urllib.request.Request(f'http://127.0.0.1:{port}/__stop', data=b'',
                headers={'X-Genesis-Token': session['token']}, method='POST')
            with urllib.request.urlopen(request, timeout=3) as response:
                if response.status == 200:
                    stopped += 1
        except (OSError, ValueError, KeyError):
            # Stale session metadata never authorizes terminating a PID.
            pass
    print(f'Stop requested for {stopped} Exodus visual server(s). No other processes selected.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['menu', 'js', 'wasm'], default='menu')
    parser.add_argument('--build-only', action='store_true', help='Prepare/build without opening a browser')
    parser.add_argument('--stop', action='store_true', help='Stop this repository\'s registered visual servers')
    args = parser.parse_args()
    if args.stop:
        stop_sessions()
        return 0
    build()
    if args.build_only:
        return 0
    handler = functools.partial(Handler, directory=str(LOCAL / 'dist'))
    with http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler) as server:
        server.daemon_threads = True
        server.stop_token = uuid.uuid4().hex
        server.stop_requested = threading.Event()
        sessions = LOCAL / 'sessions'
        sessions.mkdir(exist_ok=True)
        session_file = sessions / (server.stop_token + '.json')
        session_file.write_text(json.dumps({'pid': os.getpid(), 'port': server.server_port,
                                            'token': server.stop_token}))
        url = f'http://127.0.0.1:{server.server_port}/'
        if args.mode != 'menu':
            url += 'poc/?mode=' + args.mode
        print('\n[3/3] Visual testing ready: ' + url + '\nKeep this console open; Ctrl+C stops the server.', flush=True)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        chrome_paths = [Path(os.environ.get(key, '')) / 'Google/Chrome/Application/chrome.exe'
                        for key in ('PROGRAMFILES', 'PROGRAMFILES(X86)', 'LOCALAPPDATA')]
        chrome = next((path for path in chrome_paths if path.is_file()), None)
        if chrome:
            subprocess.Popen([str(chrome), '--new-window', '--start-maximized', url])
        else:
            webbrowser.open(url)
        try:
            # Windows cannot reliably interrupt an unbounded lock wait with Ctrl+C.
            while not server.stop_requested.wait(timeout=0.2):
                pass
        except KeyboardInterrupt:
            print('\nStopping visual server.', flush=True)
        finally:
            server.shutdown()
            session_file.unlink(missing_ok=True)
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        print('\nERROR: ' + str(error), file=sys.stderr, flush=True)
        raise SystemExit(1)
