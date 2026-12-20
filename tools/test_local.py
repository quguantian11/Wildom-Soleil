import json, hashlib, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
import pin
from budget import reserve
from collections import Counter
import sqlite3
from app.services import budget

class Checks(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root=Path(d.name)
        self.p=self.root/'holds.db'
    def test_race(self):
        with ThreadPoolExecutor(8) as pool:
            results=list(pool.map(lambda i:reserve(self.p,str(i),50,10),range(20)))
        self.assertEqual(Counter(results), {'allow':5, 'global':15})
        self.assertEqual(results.count('allow'),5)
        self.assertEqual(results.count('global'),15)
        with sqlite3.connect(self.p) as db:
            self.assertEqual(db.execute("select count(*),sum(amount) from holds").fetchone(),(5,50))
        db.close()

    def test_transient_writer(self):
        with sqlite3.connect(self.p) as holder:
            holder.execute("BEGIN IMMEDIATE")
            with patch.object(budget,"sleep",side_effect=lambda _: holder.rollback()) as pause:
                self.assertEqual(reserve(self.p,'a',50,10),'allow')
                pause.assert_called_once()
        holder.close()

    def test_window(self):
        for t in range(3):
            self.assertEqual(reserve(self.p,'a',100,1,t),'allow')
        self.assertEqual(reserve(self.p,'a',100,1,59),'limited')
        self.assertEqual(reserve(self.p,'a',100,1,60),'allow')
    def test_daily(self):
        for t in range(10):
            self.assertEqual(reserve(self.p,'a',100,1,61*t),'allow')
        self.assertEqual(reserve(self.p,'a',100,1,700),'limited')
        self.assertEqual(reserve(self.p,'a',100,1,86401),'allow')
    def test_global(self):
        for t in range(30):
            self.assertEqual(reserve(self.p,str(t),100,1,0),'allow')
        self.assertEqual(reserve(self.p,'more',100,1,1),'global')
    def test_fail_closed(self):
        self.assertEqual(reserve(self.root,'x',10,1),'disabled')
        self.assertEqual(reserve(self.p,'x',0,1),'disabled')
        self.assertEqual(reserve(self.p,'x',10,0),'disabled')
    def test_wrong_hash(self):
        self.p.write_bytes(b'{}')
        with self.assertRaises(SystemExit):
            pin.main(self.p)
    def test_roundtrip(self):
        manifest=(pin.ROOT/'package.rc1.json').read_bytes()
        (self.root/'package.rc1.json').write_bytes(manifest)
        pkg=json.loads(manifest)
        entries={'':pkg,'node_modules/transitive':{'version':'2.0.0'}}
        for g in ('dependencies','devDependencies'):
            for k in pkg[g]:
                entries['node_modules/'+k]={'version':'1.2.3'}
        raw=json.dumps(dict(packages=entries,lockfileVersion=3)).encode()
        self.p.write_bytes(raw)
        with patch.object(pin,'ROOT',self.root),patch.object(pin,'EXPECTED',hashlib.sha256(raw).hexdigest()),patch('builtins.print'):
            pin.main(self.p)
            pin.main(self.p)
        data=json.loads((self.root/'package-lock.json').read_bytes())['packages']
        self.assertEqual(data[''],json.loads((self.root/'package.json').read_bytes()))
        self.assertNotIn('latest',str(data['']))
        self.assertEqual({k:v for k,v in data.items() if k},{k:v for k,v in entries.items() if k})
if __name__=='__main__':
    unittest.main()
