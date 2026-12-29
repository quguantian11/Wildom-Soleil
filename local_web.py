"""Loopback-only HTTP bridge to the existing FastAPI ASGI app. No external server install."""
import asyncio, getpass, json, os, secrets, sys, warnings, webbrowser
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
import httpx
from app.main import app
from app.services import llm

ROOT=Path(__file__).resolve().parent
PUBLIC=ROOT/'web'
HOST='127.0.0.1'
MODEL='qwen3.7-plus'

def settings():
    llm.local_key=None
    for name in ('LLM_API_KEY','LLM_MODEL','LLM_BASE_URL','WISDOM_TEST_AUTHORIZED','WISDOM_LIVE'):
        os.environ.pop(name,None)
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        sys.exit('需要本人使用本机终端。')
    print('问光 Wildom Soleil ｜ 本机网页体验')
    print('直接按回车：离线演示，不连接模型。')
    print('输入 CHAT6：允许问光在本机网页调用北京百炼 qwen3.7-plus。')
    print('每次将发送当前内容和最近三轮对话，请避免隐私信息。')
    print('确认用完即停仍开启且有免费额度后再选。滚动24小时共6次，含此前单次测试。失败也占一次。')
    choice=input('请选择：').strip()
    if not choice:
        return False
    if choice!='CHAT6':
        sys.exit('已取消。')
    from qwen_check import workspace_id
    workspace=workspace_id()
    with warnings.catch_warnings():
        warnings.simplefilter('error',getpass.GetPassWarning)
        key=getpass.getpass('专用 API Key（不回显）：').strip()
    if not key.startswith('sk-') or len(key)<15 or not key.isascii() or not key.isprintable() or ' ' in key:
        sys.exit('密钥格式无效，未发送请求。')
    ledger=Path.home()/'.wisdom-qwen-local'/'holds.db'
    ledger.parent.mkdir(mode=0o700,exist_ok=True)
    if not ledger.exists():
        ledger.touch(mode=0o600,exist_ok=False)
    if not ledger.is_file() or ledger.is_symlink():
        sys.exit('本地账本不可用')
    llm.local_key=key
    os.environ.update(LLM_MODEL=MODEL,WISDOM_LIVE='1',
        LLM_BASE_URL=f'https://{workspace}.cn-beijing.maas.aliyuncs.com/compatible-mode/v1',
        WISDOM_LEDGER=str(ledger),WISDOM_TEST_AUTHORIZED='1',WISDOM_CAP_MICRO='6000000',
        WISDOM_MAX_CALL_MICRO='1000000')
    return True

class Server(ThreadingHTTPServer):
    allow_reuse_address=False
    def __init__(self,live):
        self.live=live
        self.ticket=secrets.token_urlsafe(32)
        super().__init__((HOST,0),Handler)
        self.host=f'{HOST}:{self.server_port}'
        self.url='http://'+self.host
    def handle_error(self,*args):
        print('本机请求中断。')

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def setup(self):
        super().setup()
        self.connection.settimeout(15)
    def respond(self,status,data=b'',mime='application/json'):
        self.send_response(status)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Cross-Origin-Resource-Policy','same-origin')
        self.send_header('Content-Security-Policy',"default-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    async def route(self,body):
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url='http://local') as c:
            return await c.request(self.command,self.path,content=body,headers={'Content-Type':'application/json'})
    def handle_request(self):
        srv=self.server
        if self.headers.get('Host')!=srv.host or self.headers.get('Origin',srv.url)!=srv.url:
            return self.respond(403)
        path=urlsplit(self.path).path
        assets={'/':('index.html','text/html'),'/app.js':('app.js','text/javascript'),
                '/style.css':('style.css','text/css'),'/landscape.svg':('landscape.svg','image/svg+xml')}
        if self.command=='GET' and path in assets:
            file,mime=assets[path]
            return self.respond(200,(PUBLIC/file).read_bytes(),mime)
        ticket=self.headers.get('X-Wisdom','')
        if not ticket.isascii() or not secrets.compare_digest(ticket,srv.ticket):
            return self.respond(403)
        body=None
        if self.command=='POST':
            if path!='/api/chat' or self.headers.get('Origin')!=srv.url or self.headers.get_content_type()!='application/json':
                return self.respond(403)
            try: size=int(self.headers.get('Content-Length','0'))
            except ValueError: return self.respond(400)
            if not 0<size<=65536 or 'Transfer-Encoding' in self.headers:
                return self.respond(413)
            body=self.rfile.read(size)
        elif path=='/api/status':
            return self.respond(200,json.dumps({'live':srv.live}).encode())
        elif path!='/api/quotes/random':
            return self.respond(404)
        r=asyncio.run(self.route(body))
        self.respond(r.status_code,r.content)
    do_GET=do_POST=handle_request

def launch():
    live=settings()
    with Server(live) as server:
        url=server.url+'/#'+server.ticket
        print('浏览器即将打开。请保持此窗口运行，结束时按 Ctrl+C。')
        print('若未打开，请在本机浏览器粘贴下方临时地址。请勿分享或截图地址。')
        print(url,flush=True)
        try: webbrowser.open(url)
        except Exception: pass
        server.serve_forever()

if __name__=='__main__':
    try: launch()
    except (KeyboardInterrupt,EOFError,getpass.GetPassWarning):
        print('本机体验已关闭。')
