import tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from server import SyncStore, PAGE

def event(i,kind='user',text='demo'):
    return dict(id=f'e{i}',conversation='c1',kind=kind,text=text,clock=i,device='d1')
class SyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.s=SyncStore(Path(self.tmp.name)/'test.sqlite')
    def tearDown(self): self.tmp.cleanup()
    def test_roundtrip(self):
        a=self.s.sync('alice',0,[event(1)]); b=self.s.sync('alice',0,[]); self.assertEqual(a['events'],b['events']); self.assertEqual(a['ack'],['e1'])
    def test_replay(self):
        a=self.s.sync('alice',0,[event(1)]); b=self.s.sync('alice',0,[event(1)]); self.assertEqual(a,b)
    def test_scope_isolation(self):
        self.s.sync('alice',0,[event(1)]); self.assertEqual(self.s.sync('bob',0,[])['events'],[])
    def test_collision_rollback(self):
        self.s.sync('alice',0,[event(1)])
        with self.assertRaises(ValueError): self.s.sync('alice',0,[event(2),event(1,text='changed')])
        self.assertEqual(len(self.s.sync('alice',0,[])['events']),1)
    def test_cursor(self):
        a=self.s.sync('alice',0,[event(1)]); b=self.s.sync('alice',a['cursor'],[event(2)]); self.assertEqual(b['events'],[event(2)])
    def test_pagination(self):
        for i in range(0,PAGE+7,50): self.s.sync('alice',0,[event(j) for j in range(i,min(i+50,PAGE+7))])
        a=self.s.sync('alice',0,[]); self.assertTrue(a['more']); b=self.s.sync('alice',a['cursor'],[]); self.assertEqual(len(b['events']),7); self.assertFalse(b['more'])
    def test_invalid(self):
        for bad in (-1,True,'0'):
            with self.assertRaises(ValueError): self.s.sync('alice',bad,[])
        with self.assertRaises(ValueError): self.s.sync('alice',0,[event(1,kind='unknown')])
    def test_tombstone(self):
        self.s.sync('alice',0,[event(1),event(2,'delete','')]); self.assertEqual(self.s.sync('alice',0,[])['events'][-1]['kind'],'delete')
    def test_persistence(self):
        self.s.sync('alice',0,[event(1)]); self.assertEqual(SyncStore(self.s.path).sync('alice',0,[])['events'],[event(1)])
if __name__=='__main__': unittest.main()
