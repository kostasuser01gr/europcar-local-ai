import json, tempfile, threading, unittest, urllib.request, urllib.error
from pathlib import Path
from server import SyncStore, serve
from test_sync import event

class HTTPTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.http=serve(SyncStore(Path(self.tmp.name)/'http.sqlite'),{'alice':'a'*32,'bob':'b'*32},0)
        self.thread=threading.Thread(target=self.http.serve_forever,daemon=True); self.thread.start(); self.url=f'http://127.0.0.1:{self.http.server_address[1]}'
    def tearDown(self):
        self.http.shutdown(); self.http.server_close(); self.thread.join(); self.tmp.cleanup()
    def post(self, token, events, cursor=0):
        req=urllib.request.Request(self.url+'/api/sync',data=json.dumps(dict(cursor=cursor,events=events)).encode(),headers={'Authorization':'Bearer '+token,'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=3) as r: return json.load(r)
    def test_auth(self):
        with self.assertRaises(urllib.error.HTTPError) as e: self.post('invalid',[])
        self.assertEqual(e.exception.code,401)
    def test_two_clients_and_isolation(self):
        self.post('a'*32,[event(1)]); b=self.post('a'*32,[]); self.assertEqual(b['events'],[event(1)])
        self.assertEqual(self.post('b'*32,[])['events'],[])
        self.post('a'*32,[event(2)],b['cursor']); self.assertEqual(self.post('a'*32,[])['events'],[event(1),event(2)])
    def test_static(self):
        with urllib.request.urlopen(self.url,timeout=3) as r: self.assertIn(b'Europcar AI',r.read())
