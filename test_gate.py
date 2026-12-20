import asyncio, hashlib, json, os, tempfile, unittest
from unittest.mock import patch
from pathlib import Path
import httpx
from app.main import app
from tools import import_lock

class Gate(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/'holds.db'
        self.path.touch()
        env=patch.dict(os.environ,dict(WISDOM_LIVE='1', WISDOM_TEST_AUTHORIZED='1',
            WISDOM_LEDGER=str(self.path), WISDOM_CAP_MICRO='100',WISDOM_MAX_CALL_MICRO='10',
            LLM_API_KEY='offline-placeholder',LLM_BASE_URL='https://mock.invalid',LLM_MODEL='mock'))
        env.start()
        self.addCleanup(env.stop)
        self.c=httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url='http://local')
        self.addAsyncCleanup(self.c.aclose)
        mock=patch.object(httpx.AsyncClient,'post',return_value=httpx.Response(200,
            request=httpx.Request('POST','https://mock.invalid'),
            json={'choices':[{'message':{'content':'模拟'}}]}))
        self.upstream=mock.start()
        self.addCleanup(mock.stop)

    async def send(self,msg='今天工作好累'):
        r=await self.c.request('POST','/api/chat',json={'message':msg})
        self.assertTrue(r.json()['reply'])
        return r.status_code,r.json()['mode']

    async def test_concurrency(self):
        result=await asyncio.gather(*(self.send() for _ in range(8)))
        self.assertEqual(result.count((200,'live')),3)
        self.assertEqual(result.count((429,'limited')),5)
        self.assertEqual(self.upstream.await_count,3)

    async def test_locked_ledger(self):
        import sqlite3
        from contextlib import closing
        with closing(sqlite3.connect(self.path)) as holder:
            holder.execute("BEGIN IMMEDIATE")
            with patch('app.services.budget._WAIT',.15), self.assertLogs('app.services.budget') as log:
                self.assertEqual(await self.send(),(503,'unavailable'))
            self.assertIn('SQLITE_BUSY',str(log.output))
            self.upstream.assert_not_called()
        self.assertEqual(await self.send(),(200,'live'))
        self.upstream.assert_awaited_once()

    async def test_missing(self):
        for name in ('WISDOM_TEST_AUTHORIZED','WISDOM_CAP_MICRO','WISDOM_MAX_CALL_MICRO','WISDOM_LEDGER'):
            with patch.dict(os.environ,{name:''}):
                self.assertEqual(await self.send(),(503,'unavailable'))
        self.path.unlink()
        self.assertEqual(await self.send(),(503,'unavailable'))
        self.assertFalse(self.path.exists())
        self.upstream.assert_not_called()

    async def test_timeout_spends_reservation(self):
        os.environ['WISDOM_CAP_MICRO']='10'
        self.upstream.side_effect=httpx.ReadTimeout('mock')
        self.assertEqual(await self.send(),(200,'fallback'))
        self.assertEqual(await self.send(),(503,'unavailable'))
        self.upstream.assert_awaited_once()

    async def test_priority(self):
        os.environ['WISDOM_CAP_MICRO']='1'
        self.assertEqual(await self.send(),(503,'unavailable'))
        self.assertEqual(await self.send('我想死'),(200,'safety'))
        self.assertEqual(await self.send('帮我算命'),(200,'boundary'))
        os.environ['WISDOM_LIVE']='0'
        self.assertEqual(await self.send(),(200,'demo'))
        self.upstream.assert_not_called()

    def test_lock_import(self):
        root=self.path.parent
        pkg=json.loads((import_lock.ROOT/'package.json').read_bytes())
        (root/'package.json').write_text(json.dumps(pkg))
        entries={'':dict(pkg,version='3.1.0'),'node_modules/other':{'version':'1.0.0'}}
        for g in ('dependencies','devDependencies'):
            for k,v in pkg[g].items():
                entries['node_modules/'+k]={'version':v}
        raw=json.dumps(dict(packages=entries,version='3.1.0')).encode()
        self.path.write_bytes(raw)
        with patch.object(import_lock,'ROOT',root):
            with self.assertRaises(SystemExit):
                import_lock.main(self.path)
            with patch.object(import_lock,'EXPECTED',hashlib.sha256(raw).hexdigest()),patch('builtins.print'):
                import_lock.main(self.path)
                import_lock.main(self.path)
            result=json.loads((root/'package-lock.json').read_bytes())
            entries['']['version']=pkg['version']
            self.assertEqual(result['packages'],entries)
            self.assertEqual(result['version'],pkg['version'])

if __name__=='__main__':
    unittest.main()
