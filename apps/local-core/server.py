"""Loopback-only development sync node; no paid services or external requests."""
import argparse, hashlib, hmac, json, os, re, sqlite3
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_BODY = 256 * 1024
PAGE = 200
ID = re.compile(r'^[A-Za-z0-9_-]{1,80}$')

class SyncStore:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.executescript('''PRAGMA journal_mode=WAL;
            CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY AUTOINCREMENT,
              scope TEXT NOT NULL, eid TEXT NOT NULL, payload TEXT NOT NULL, UNIQUE(scope,eid));
            CREATE INDEX IF NOT EXISTS events_scope_seq ON events(scope,seq);''')
    def connect(self):
        return sqlite3.connect(self.path, timeout=5)
    def sync(self, scope, cursor, events):
        if type(cursor) is not int or cursor < 0 or cursor > 2**53-1 or not isinstance(events,list) or len(events)>100:
            raise ValueError('invalid sync envelope')
        validated=[]
        for e in events:
            if not isinstance(e,dict) or set(e)!={'id','conversation','kind','text','clock','device'}:
                raise ValueError('invalid event fields')
            if any(not isinstance(e[k],str) or not ID.fullmatch(e[k]) for k in ('id','conversation','device')):
                raise ValueError('invalid identifier')
            if e['kind'] not in ('title','user','assistant','delete') or not isinstance(e['text'],str) or len(e['text'])>20000 or type(e['clock']) is not int or not 0<=e['clock']<=2**53-1:
                raise ValueError('invalid event content')
            if e['kind']=='delete' and e['text']!='': raise ValueError('invalid tombstone')
            validated.append((e['id'],json.dumps(e,sort_keys=True,ensure_ascii=False,separators=(',',':'))))
        with closing(self.connect()) as db, db:
            db.execute('BEGIN IMMEDIATE')
            for eid,payload in validated:
                row=db.execute('SELECT payload FROM events WHERE scope=? AND eid=?',(scope,eid)).fetchone()
                if row and row[0]!=payload: raise ValueError('event ID collision')
                if not row: db.execute('INSERT INTO events(scope,eid,payload) VALUES(?,?,?)',(scope,eid,payload))
            rows=db.execute('SELECT seq,payload FROM events WHERE scope=? AND seq>? ORDER BY seq LIMIT ?', (scope,cursor,PAGE+1)).fetchall()
        more=len(rows)>PAGE; rows=rows[:PAGE]
        return {'cursor':rows[-1][0] if rows else cursor,'more':more,'events':[json.loads(r[1]) for r in rows],'ack':[e[0] for e in validated]}

def serve(store, tokens, port):
    token_hashes={k:hashlib.sha256(v.encode()).digest() for k,v in tokens.items()}
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, fmt,*args): pass # avoid logging messages or credentials
        def reply(self,status,data,mime='application/json'):
            raw=json.dumps(data,ensure_ascii=False).encode() if mime=='application/json' else data
            self.send_response(status); self.send_header('Content-Type',mime)
            self.send_header('Content-Length',str(len(raw))); self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff'); self.send_header('Referrer-Policy','no-referrer')
            self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers(); self.wfile.write(raw)
        def valid_host(self): return self.headers.get('Host') in (f'127.0.0.1:{port}',f'localhost:{port}')
        def do_GET(self):
            if not self.valid_host(): return self.reply(403,{'error':'host rejected'})
            files={'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','text/javascript; charset=utf-8'),'/style.css':('style.css','text/css; charset=utf-8'),'/sw.js':('sw.js','text/javascript; charset=utf-8')}
            if self.path not in files: return self.reply(404,{'error':'not found'})
            name,mime=files[self.path]; self.reply(200,(ROOT/'web'/name).read_bytes(),mime)
        def do_POST(self):
            if not self.valid_host() or self.headers.get('Origin') not in (None,f'http://127.0.0.1:{port}',f'http://localhost:{port}'): return self.reply(403,{'error':'origin rejected'})
            if self.path!='/api/sync': return self.reply(404,{'error':'not found'})
            auth=self.headers.get('Authorization',''); digest=hashlib.sha256(auth[7:].encode()).digest() if auth.startswith('Bearer ') else b''
            scope=next((k for k,v in token_hashes.items() if hmac.compare_digest(v,digest)),None)
            if scope is None: return self.reply(401,{'error':'unauthorized'})
            try:
                length=int(self.headers.get('Content-Length','0'))
                if not 0<length<=MAX_BODY: return self.reply(413,{'error':'payload limit'})
                data=json.loads(self.rfile.read(length))
                if not isinstance(data,dict) or set(data)!={'cursor','events'}: raise ValueError('invalid request')
                self.reply(200,store.sync(scope,data['cursor'],data['events']))
            except (ValueError,TypeError,UnicodeError,RecursionError): self.reply(400,{'error':'invalid event or request'})
            except sqlite3.Error: self.reply(503,{'error':'database unavailable'})
    httpd = ThreadingHTTPServer(('127.0.0.1',port),Handler)
    port = httpd.server_address[1]
    return httpd

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--port',type=int,default=8765); parser.add_argument('--db',default='sync.sqlite3'); args=parser.parse_args()
    tokens=json.loads(os.environ.get('EUROPCAR_SYNC_TOKENS','{}'))
    if not isinstance(tokens,dict) or not tokens or any(not isinstance(k,str) or not ID.fullmatch(k) or not isinstance(v,str) or len(v)<32 for k,v in tokens.items()) or len(set(tokens.values()))!=len(tokens):
        raise SystemExit('Set EUROPCAR_SYNC_TOKENS to JSON mapping of scopes to distinct random tokens (>=32 chars).')
    print(f'Development node: http://127.0.0.1:{args.port} (synthetic data only)')
    serve(SyncStore(args.db),tokens,args.port).serve_forever()
