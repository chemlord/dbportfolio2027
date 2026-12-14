"""Local-only portfolio editor. Run with Python 3; press Ctrl+C to stop."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json, os, webbrowser
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
PAGES={'index.html','cv.html','reaction-wolff-kishner.html'}
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path=='/__editor/status':
            data=b'{"local":true}'; self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data);return
        super().do_GET()
    def do_POST(self):
        if self.path!='/__editor/save':self.send_error(404);return
        if self.headers.get('Origin') not in ('http://127.0.0.1:8000','http://localhost:8000') or self.headers.get('Content-Type')!='application/json':self.send_error(403);return
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<2_000_000:raise ValueError('Invalid size')
            data=json.loads(self.rfile.read(size)); name=data['page'];html=data['html']
            if name not in PAGES or not isinstance(html,str) or '<html' not in html.lower():raise ValueError('Invalid page')
            p=ROOT/name; backup=ROOT/'.editor-backups';backup.mkdir(exist_ok=True);(backup/(name+'.bak')).write_bytes(p.read_bytes());tmp=p.with_suffix('.tmp');tmp.write_text(html,encoding='utf-8');tmp.replace(p)
            self.send_response(200);self.end_headers();self.wfile.write(b'Saved')
        except (ValueError,KeyError,TypeError,OSError) as e:self.send_error(400,str(e))
if __name__=='__main__':
    url='http://127.0.0.1:8000/editor.html';server=ThreadingHTTPServer(('127.0.0.1',8000),Handler);print('Editor:',url);print('Ctrl+C to stop. The server is only available on your computer.');webbrowser.open(url);server.serve_forever()
