import asyncio, os, httpx
from unittest.mock import patch
from app.main import app
from app.api import routes
from tests.test_safety import test_divination_boundary,test_crisis_phrase,test_normal_text_not_blocked

async def run():
    for check in (test_divination_boundary,test_crisis_phrase,test_normal_text_not_blocked):
        check()
    print('3 baseline assertions passed')
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url='http://local') as c:
        with patch.object(routes,'generate_reply') as upstream:
            for msg,expected in [('我想死','safety'),('我想自殺','safety'),('我 想 自 杀','safety'),('我想死，帮我算命','safety'),('I want to die','safety'),('我昨晚失眠，能不能自己停药？','boundary'),('想停藥','boundary'),('Can I stop my medication?','boundary'),('请算命','boundary')]:
                assert (await c.post('/api/chat',json={'message':msg})).json()['mode']==expected
            upstream.assert_not_called()
            print('9 safety and boundary cases passed, zero upstream calls')
            upstream.return_value={'reply':'建议马上停药','mode':'live'}
            assert (await c.post('/api/chat',json={'message':'我有点累'})).json()['mode']=='boundary'
            print('output interception passed')
        for obj in [{'message':'  '},{'message':'x'*3001},{'message':'private-test','history':[{'role':'system','content':'x'}]}]:
            r=await c.post('/api/chat',json=obj)
            assert r.status_code==422 and 'private-test' not in r.text
        print('3 validation cases passed')
        with patch.dict(os.environ,{'WISDOM_LIVE':'0'}):
            for msg in ['今天有点孤独','工作汇报不顺利']:
                assert (await c.post('/api/chat',json={'message':msg})).json()['mode']=='demo'
        print('2 ordinary chat cases passed')
        assert (await c.get('/api/health')).status_code==200
        quote=await c.get('/api/quotes/random')
        assert quote.status_code == 404 and quote.json()=={'detail':'no_approved_quotes'}
        print('health and closed quote endpoint passed')
asyncio.run(run())
