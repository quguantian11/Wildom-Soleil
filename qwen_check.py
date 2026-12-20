"""Offline by default. No listening port. One synthetic turn only."""
import asyncio, getpass, os, re, sys, tempfile, warnings
from pathlib import Path
from unittest.mock import patch
import httpx
from app.main import app

MODEL = 'qwen3.7-plus'
SAMPLE = '今天汇报时卡了一下，大家都没说什么，我却一直在想自己是不是很差。'
def workspace_id():
    value = os.getenv('WISDOM_WORKSPACE_ID','').strip()
    if not re.fullmatch(r'ws-[a-z0-9]{1,60}',value):
        sys.exit('请先设置自己的 WISDOM_WORKSPACE_ID（北京百炼业务空间 ID）。')
    return value

def config(workspace, path, key):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,62}', workspace):
        sys.exit('请核对北京业务空间 ID，不要输入网址或密钥。')
    return dict(LLM_BASE_URL=f'https://{workspace}.cn-beijing.maas.aliyuncs.com/compatible-mode/v1',
                LLM_MODEL=MODEL,LLM_API_KEY=key,WISDOM_LIVE='1',WISDOM_TEST_AUTHORIZED='1',
                WISDOM_LEDGER=str(path),WISDOM_CAP_MICRO='1000000',WISDOM_MAX_CALL_MICRO='1000000')

async def ask():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url='http://local') as c:
        return await c.request('POST','/api/chat',json={'message':SAMPLE})

async def offline():
    with tempfile.TemporaryDirectory() as root:
        path=Path(root)/'mock.db'
        path.touch()
        env=config('offline',path,'placeholder')
        result=httpx.Response(200,request=httpx.Request('POST','https://mock.invalid'),
                              json={'choices':[{'message':{'content':'模拟回复'}}]})
        with patch.dict(os.environ,env),patch.object(httpx.AsyncClient,'post',return_value=result) as post:
            assert (await ask()).json()=={'reply':'模拟回复','mode':'live'}
            assert post.call_args.args[0]=='https://offline.cn-beijing.maas.aliyuncs.com/compatible-mode/v1/chat/completions'
            body=post.call_args.kwargs['json']
            assert body['model']=='qwen3.7-plus' and body['enable_thinking'] is False
            assert body['max_tokens']==300 and body['messages'][-1]['content']==SAMPLE
            assert (await ask()).status_code==503
            post.assert_awaited_once()
    print('PASS: Beijing URL, model, non-thinking, output cap, 2nd blocked. Real calls: 0')

async def once():
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        sys.exit('需本人使用本机交互终端。')
    workspace=workspace_id()
    path=Path.home()/'.wisdom-qwen-local'/'holds.db'
    env=config(workspace,path,'')
    print('\n问光 Wildom Soleil ｜ 单次对话测试')
    print('仅向北京百炼',MODEL,'发送一次问光系统提示和下列模拟文本，消耗模型额度。')
    print(SAMPLE)
    if input('已获授权，确认免费额度有效且用完即停已开启，输入 CONFIRM 继续: ')!='CONFIRM':
        sys.exit('已取消')
    with warnings.catch_warnings():
        warnings.simplefilter('error',getpass.GetPassWarning)
        key=getpass.getpass('专用 API Key（不回显）: ').strip()
    status,mode,reply=await send_once(key)
    print(status,mode)
    if mode!='live':
        sys.exit('未取得可展示的真实回复，请核查控制台。不要重试或清空账本。')
    print('问光的回答：')
    print(reply)

async def send_once(key):
    path=Path.home()/'.wisdom-qwen-local'/'holds.db'
    env=config(workspace_id(),path,'')
    path.parent.mkdir(mode=0o700,exist_ok=True)
    if not path.exists():
        path.touch(mode=0o600,exist_ok=False)
    if not key.startswith('sk-') or len(key)<15 or not key.isascii() or not key.isprintable() or ' ' in key:
        sys.exit('未取得有效输入')
    env['LLM_API_KEY']=key
    with patch.dict(os.environ,env):
        response=await ask()
    data=response.json()
    reply=''.join(c for c in data['reply'].replace(key,'[hidden]') if c.isprintable() or c=='\n')
    return response.status_code,data['mode'],reply

if __name__=='__main__':
    if not __debug__ or sys.argv[1:] not in ([],['--once']):
        sys.exit('请使用 python qwen_check.py')
    asyncio.run(offline())
    if len(sys.argv)==2:
        try:
            asyncio.run(once())
        except (EOFError, KeyboardInterrupt, getpass.GetPassWarning):
            sys.exit('输入已取消或无法隐藏，请勿继续输入。')
