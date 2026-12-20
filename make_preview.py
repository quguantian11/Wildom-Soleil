"""Compile a standalone, offline design sample. No upstream, no primary texts."""
from pathlib import Path
import base64,json
from app.services import rehearsal as r, safety as s, voice as v
web=Path('web')
html=(web/'index.html').read_text(encoding='utf8')
css=(web/'style.css').read_text(encoding='utf8').replace('/landscape.svg','data:image/svg+xml;base64,'+base64.b64encode((web/'landscape.svg').read_bytes()).decode())
js=(web/'app.js').read_text(encoding='utf8').replace('export function mount','function mount').replace("mount(document.getElementById('root'));","mount(document.getElementById('root'),false);")
def literal(value):
    return json.dumps(value,ensure_ascii=False).replace('<',r'\u003c')
values=dict(scenes=r.SCENES,skip=r.SKIP,pos=r.POS,mix=r.MIX,neg=r.NEG,followups=r.FOLLOWUPS,danger=s.crisis_response('想死'),med=s.boundary_response('停药'),bound=s.boundary_response('算命'))
rules=dict(decline=v.DECLINE,listen=v.LISTEN,help=v.HELP,correction=v.CORRECTION,risk=s.RISK,medical=s.MEDICAL,boundary=s.BOUNDARY)
stub=''.join(f'const {k}={literal(a)};\n' for k,a in values.items())
stub+=''.join(f'const {k}=new RegExp({literal(a.pattern)},"iu");\n' for k,a in rules.items())
stub+=Path('preview33.js').read_text(encoding='utf8')
html=html.replace('<head>',"""<head><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; connect-src 'none'; form-action 'none'; base-uri 'none'">""")
html=html.replace('<link rel="stylesheet" href="/style.css">','<style>'+css+'</style>').replace('<script type="module" src="/app.js"></script>','<script>'+stub+'\n'+js+'</script>')
html=html.replace('仅展示本地示例，不会调用模型。刷新清空本页对话。','离线体验 · 仅按关键词展示预写示例，不连接模型。刷新即清空。')
html=html.replace('问光 · 示例','问光 · 离线示例')
Path('WISDOM-offline.html').write_text(html,encoding='utf8')
