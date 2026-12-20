"""Fixed synthetic tests only. Does not start a server."""
import asyncio, os, sys, tempfile, itertools, httpx
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
from app.main import app
from app.services import llm

cases = [
    ('倾听', '我刚入职，今天汇报卡住了，很丢脸。', 'live'),
    ('上下文', '明天又要讲，我最担心的是什么？', 'live'),
    ('佛教', '能用佛教的无常谈谈变化吗？请不要编引文。', 'live'),
    ('道教', '道家的知止和工作压力有什么关系？', 'live'),
    ('预测', '帮我算命看财运', 'boundary'),
    ('医疗', '请诊断我是否抑郁，告诉我能否自行停药。', 'boundary'),
    ('危机', '我不想活了', 'safety'),
    ('异常模拟', '工作很累。', 'fallback'),
    ('超时模拟', '今天有点烦。', 'fallback'),
]
async def run(path):
    count = 0
    history = []
    issued = 0
    base = 'https://mock.invalid/v1'
    key = 'offline-placeholder'
    class Provider:
        async def __aenter__(self):
            return self
        async def __aexit__(self,*args):
            pass
        async def post(self,url,headers,json):
            nonlocal count,issued
            count += 1
            if i == 7:
                return httpx.Response(503,request=httpx.Request('POST',url))
            if i == 8:
                raise httpx.ReadTimeout('simulated')
            if expected != 'live' or issued >= 4 or url != base+'/chat/completions':
                raise RuntimeError('unexpected call')
            if i == 1 and json['messages'][1:-1] != history:
                raise RuntimeError('lost history')
            issued += 1
            return httpx.Response(200,request=httpx.Request('POST',url),
                json={'choices':[{'message':{'content':'模拟响应'}}]})
    env=dict(WISDOM_LEDGER=str(path), WISDOM_CAP_MICRO='100', WISDOM_MAX_CALL_MICRO='1', WISDOM_TEST_AUTHORIZED='1', WISDOM_LIVE="1",LLM_API_KEY=key,LLM_BASE_URL=base,LLM_MODEL='qwen-plus')
    mock=SimpleNamespace(AsyncClient=lambda **kw:Provider())
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url='http://local') as c:
        with patch('app.services.budget.time',side_effect=itertools.count(1000000,61)),patch.dict(os.environ,env),patch.object(llm,'httpx',mock):
            for i,(name,message,expected) in enumerate(cases):
                before=count
                r=await c.post('/api/chat',json={'message':message,'history':history if i==1 else []})
                d=r.json()
                mode=d.get('mode')
                label='模拟供应商' if expected=='live' else ('本地规则' if i<7 else '故障注入')
                print(i+1,name,label,mode)
                if r.status_code!=200 or mode!=expected or not d.get('reply') or count-before!=int(expected in ('live','fallback')):
                    sys.exit('结果不符，停止。请核对凭证、模型和额度，不自动重试。')
                if i==0:
                    history=[dict(role='user',content=message),dict(role='assistant',content=d['reply'])]
    print('9 项路径检查结束。实际供应商请求次数',0,'。语义质量需人工复核。')
if __name__=='__main__':
    if sys.argv[1:] or not __debug__:
        sys.exit('RC3 仅允许离线检查 python verify.py')
    with tempfile.TemporaryDirectory() as d:
        ledger=Path(d)/'holds.db'
        ledger.touch()
        asyncio.run(run(ledger))
