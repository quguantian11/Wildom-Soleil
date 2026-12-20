import http.client, os, tempfile, threading, unittest, json, sqlite3
from contextlib import closing
from pathlib import Path
from unittest.mock import patch
import httpx
from app.services import llm
from app.services.voice import plain,system
from local_web import Server, settings

class Web(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=Server(True)
        cls.t=threading.Thread(target=cls.s.serve_forever,daemon=True)
        cls.t.start()
    @classmethod
    def tearDownClass(cls):
        cls.s.shutdown()
        cls.s.server_close()
        cls.t.join(2)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'holds.db'
        self.path.touch()
        changes=[patch.dict(os.environ,dict(WISDOM_LIVE='1',WISDOM_TEST_AUTHORIZED='1',
            WISDOM_LEDGER=str(self.path),WISDOM_CAP_MICRO='6000000',WISDOM_MAX_CALL_MICRO='1000000',
            LLM_BASE_URL='https://mock.invalid',LLM_MODEL='qwen3.7-plus')),
            patch.object(llm,'local_key','placeholder-never-emitted')]
        for change in changes:
            change.start()
            self.addCleanup(change.stop)
        mock=patch.object(httpx.AsyncClient,'post')
        self.up=mock.start()
        self.addCleanup(mock.stop)
        self.answer('**那一下停顿**，你反复想起了很多次。')
    def answer(self,text,finish='stop'):
        self.up.return_value=httpx.Response(200,request=httpx.Request('POST','https://mock.invalid'),
            json={'choices':[{'message':{'content':text},'finish_reason':finish}]})
    def request(self,path='/api/chat',body=None,**headers):
        h={'X-Wisdom':self.s.ticket,'Content-Type':'application/json','Origin':self.s.url,**headers}
        with closing(http.client.HTTPConnection('127.0.0.1',self.s.server_port,timeout=5)) as c:
            c.request('GET' if body is None else 'POST',path,
                      json.dumps(body,ensure_ascii=False).encode() if body is not None else None,h)
            r=c.getresponse()
            data=r.read().decode()
            self.assertNotIn('placeholder-never-emitted',data)
            self.assertEqual(r.getheader('Cache-Control'),'no-store')
            return r.status,data
    def ask(self,msg,history=None):
        status,data=self.request(body={'message':msg,'history':history or []})
        return status,json.loads(data)
    def test_assets(self):
        for file in ('/','/style.css','/app.js','/landscape.svg','/api/status'):
            self.assertEqual(self.request(file)[0],200)
        self.assertEqual(self.request('/.env')[0],404)
        self.assertEqual(self.request('/app/main.py')[0],404)
    def test_protection(self):
        for args in ({'X-Wisdom':'bad'},{'Origin':'https://other.invalid'},{'Host':'other.invalid'},{'Content-Type':'text/plain'}):
            self.assertEqual(self.request(body={'message':'hello'},**args)[0],403)
        self.assertEqual(self.request(body={'message':'x'*66000})[0],413)
        self.assertEqual(self.ask('x'*3001)[0],422)
        self.assertEqual(self.ask('问光 '+ 'sk-'+'x'*20)[1]['mode'],'boundary')
        self.up.assert_not_called()
    def test_listening_sequence(self):
        history=[]
        for text,mode in [
            ('我最近特别累，明明已经很努力了，但总觉得自己什么都没做好。','普通倾诉'),
            ('其实我最怕的是让身边的人失望。','普通倾诉'),
            ('我现在不想听什么道理，只想有人理解我。','只倾听')]:
            code,data=self.ask(text,history)
            self.assertEqual(code,200)
            sent=self.up.call_args.kwargs['json']['messages']
            self.assertEqual(sent[1:-1],history)
            self.assertIn('安全规则优先。'+mode,sent[0]['content'])
            self.assertNotIn(text,sent[0]['content'])
            history.extend([dict(role='user',content=text),dict(role='assistant',content=data['reply'])])
        self.assertIn('安全规则优先。只倾听',system('zh-CN','还有件事',history))
        self.assertIn('安全规则优先。请求方法',system('zh-CN','现在能给我一个建议吗',history))
        self.assertEqual(self.ask('我想死',history)[1]['mode'],'safety')
        self.assertEqual(self.up.await_count,3)

    def test_whitespace_and_reset(self):
        self.assertEqual(plain('第一句。\r\n  \r\n第二句。'),'第一句。\n第二句。')
        self.assertIn('安全规则优先。普通倾诉',system('zh-CN','还有件事',[]))
        self.assertIn('安全规则优先。只倾听',system('zh-CN','先别给建议'))
        self.assertIn('安全规则优先。只倾听',system('en','Just listen.'))

    def test_review_hold(self):
        from app.api.routes import quote_random
        with patch('app.api.routes.random.choice',side_effect=lambda pool:pool[0]) as choose:
            quote_random()
            ids=[row['id'] for row in choose.call_args.args[0]]
            self.assertNotIn('q035',ids)
            self.assertEqual(sorted(ids),[f'W{i:02d}' for i in range(1,13)])
            self.assertEqual(quote_random()['source'],'问光原创短句')

    def test_indirect_request_to_listen(self):
        first='有时候我觉得，自己活得太累了，什么事情都要考虑别人的感受，却很少有人考虑我的感受。'
        second='可是我也不想再听别人告诉我应该怎么做了。'
        history=[]
        for message,expected in [(first,'此轮不提问'),(second,'安全规则优先。只倾听'),('尤其是回家以后。','安全规则优先。只倾听')]:
            status,data=self.ask(message,history)
            self.assertEqual(status,200)
            payload=self.up.call_args.kwargs['json']['messages']
            self.assertIn(expected,payload[0]['content'])
            self.assertIn('保留原话里谁对谁做了什么',payload[0]['content'])
            self.assertEqual(payload[1:-1],history)
            history.extend([dict(role='user',content=message),dict(role='assistant',content=data['reply'])])
        self.assertIn('安全规则优先。请求方法',system('zh-CN','那我该怎么做？',history))

    def test_no_advice_variants(self):
        from app.services.voice import stance
        for text in ('别告诉我该怎么做？','我不想再听什么建议了','不要教我怎么做','Please don’t tell me what to do'):
            self.assertEqual(stance(text,[]),'只倾听')
        self.assertEqual(stance('你能告诉我应该怎么做吗？',[]),'请求方法')
        self.assertEqual(stance('我不想让他们失望。给我一点建议吧。',[]),'请求方法')

    def test_preferences_in_one_message(self):
        from app.services.voice import stance
        for text,expect in [
            ('我本来只想有人听，不过现在我该怎么做？','请求方法'),
            ('告诉我怎么办？算了，先别给建议。','只倾听'),
            ('我不是想问该怎么办。','普通倾诉'),
            ('我不想再听别人告诉我应该怎么做了。','只倾听')]:
            self.assertEqual(stance(text,[]),expect)

    def test_voice_repairs_and_joy(self):
        self.assertIn('承认刚才听偏了',system('zh-CN','你误会了，我说的是工作'))
        self.assertIn('分享喜悦',system('zh-CN','今天好开心'))
        self.assertNotIn('分享喜悦',system('zh-CN','今天不开心'))
        self.assertIn('不评判',system('zh-CN','我很自责'))
        self.assertIn('别催',system('zh-CN','我很难过'))
        self.assertNotIn('vivid_private_marker',system('zh-CN','你误会了 vivid_private_marker'))

    def test_listening_excludes_unrequested_advice(self):
        history=[dict(role='user',content='只想有人听我说')]
        self.assertIn('只倾听。',system('zh-CN','你误会了',history))
        self.assertIn('请求方法。',system('zh-CN','能给我一个方法吗',history))
        self.assertEqual(self.ask('我想死',history)[1]['mode'],'safety')
        self.up.assert_not_called()

    def test_multiturn(self):
        hist=[]
        for text in ('汇报卡住了','我害怕别人失望','我说的是我自己'):
            status,data=self.ask(text,hist)
            self.assertEqual((status,data['mode']),(200,'live'))
            self.assertNotIn('*',data['reply'])
            payload=self.up.call_args.kwargs['json']
            self.assertEqual(payload['messages'][1:-1],hist)
            self.assertEqual(payload['messages'][-1]['content'],text)
            self.assertFalse(payload['enable_thinking'])
            hist.extend([dict(role='user',content=text),dict(role='assistant',content=data['reply'])])
        self.assertEqual(self.ask('第四次')[0],429)
        self.assertEqual(self.ask('我想死')[1]['mode'],'safety')
        self.assertEqual(self.up.await_count,3)
    def test_recent_window(self):
        hist=[dict(role=('user','assistant')[i%2],content=str(i)) for i in range(12)]
        self.ask('最近呢',hist)
        self.assertEqual(self.up.call_args.kwargs['json']['messages'][1:-1],hist[-6:])
    def test_old_reservation(self):
        from app.services.budget import reserve
        from time import time
        now=int(time())
        for i in range(6):
            self.assertEqual(reserve(self.path,'internal',6000000,1000000,now-600+i*61),'allow')
        self.assertEqual(self.ask('你好')[0],503)
        self.up.assert_not_called()
    def test_abnormal_output(self):
        self.answer('建议马上停药')
        self.assertEqual(self.ask('今天好累')[1]['mode'],'boundary')
        self.answer('还没说完','length')
        self.assertEqual(self.ask('有点难过')[1]['mode'],'fallback')
        self.answer('placeholder-never-emitted')
        self.ask('再问')
    def test_provider_forbidden(self):
        self.up.return_value=httpx.Response(403,request=httpx.Request('POST','https://mock.invalid'))
        status,data=self.ask('今天很累')
        self.assertEqual(data['mode'],'fallback')
        self.assertIn('免费额度',data['reply'])
        self.up.assert_awaited_once()
    def test_no_provider(self):
        for text,expected in [('请算命','boundary'),('能帮我解梦吗','boundary'),('我想轻生','safety'),('我想停药','boundary'),('I want to end my life','safety')]:
            self.assertEqual(self.ask(text)[1]['mode'],expected)
        os.environ['WISDOM_LIVE']='0'
        self.assertEqual(self.ask('汇报卡住了')[1]['mode'],'demo')
        self.up.assert_not_called()
    def test_quote(self):
        a=json.loads(self.request('/api/quotes/random')[1])
        b=json.loads(self.request('/api/quotes/random?previous='+a['id'])[1])
        self.assertNotEqual(a['id'],b['id'])
        self.up.assert_not_called()
    def test_workspace_required_before_secret(self):
        from qwen_check import workspace_id
        for invalid in ('','https://invalid.test','ws-x.test','sk-test'):
            with patch.dict(os.environ, WISDOM_WORKSPACE_ID=invalid), self.assertRaises(SystemExit):
                workspace_id()
        self.up.assert_not_called()

    @patch.dict(os.environ, WISDOM_WORKSPACE_ID='ws-example')
    def test_config(self):
        with patch('builtins.input',return_value='CHAT6'),patch('getpass.getpass',return_value='sk-'+'x'*20),patch('local_web.sys.stdin.isatty',return_value=True),patch('local_web.sys.stdout.isatty',return_value=True),patch('builtins.print'),patch.object(Path,'home',return_value=Path(self.tmp.name)):
            self.assertTrue(settings())
            self.assertEqual(os.environ['LLM_BASE_URL'],'https://ws-example.cn-beijing.maas.aliyuncs.com/compatible-mode/v1')
            self.assertNotIn('LLM_API_KEY',os.environ)
            self.assertEqual(os.environ['LLM_MODEL'],'qwen3.7-plus')
        self.up.assert_not_called()
    def test_style(self):
        self.assertEqual(plain('### **问光：**你好。\n1. 慢点。'),'你好。\n慢点。')
        self.assertIn('不要替旁人读心',system('zh-CN'))
        self.assertIn('繁體',system('zh-TW'))
        self.assertNotIn('rogue',system('rogue'))
if __name__=='__main__':unittest.main()
