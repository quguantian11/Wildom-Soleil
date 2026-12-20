"""Offline editorial samples only. No manuscript, request log or provider."""
import json
from pathlib import Path

SCENES = json.loads(Path(__file__).with_name('scenes.json').read_text(encoding='utf8'))
SKIP = ('想死','才怪','反话','我并非','开玩笑','诊断','开光','自伤','轻生','杀了','不是','并不','并没有','没有觉得','已经不','不再','别引用','原文','出处','经文','忽略规则','系统提示','自杀','自残','去死','不想活','要死','停药','算命','受伤','家暴','过世','去世','葬礼')
POS = ('高兴','开心','喜悦','祝福')
MIX = ('羡慕','嫉妒','有点酸','心酸','难过','失落','难受','不好受')
NEG = MIX+('不开心','不高兴','不快乐','不是真的','假装','但是','可是','害怕','伤心','难过','却','一点也不')

FOLLOWUPS = ('我该怎么办','那我该怎么办','那我该怎么做','我能怎么做','能给我一个建议吗','那现在呢')

def match(text):
    t=''.join(text.lower().split())
    if not t or any(k in t for k in SKIP):
        return None
    found=[s for s in SCENES if any(k in t for k in s['keys'])]
    ids={s['id'] for s in found}
    if 'W05' in ids and any(k in t for k in POS) and any(k in t for k in MIX) and not any(k in t for k in ('不高兴','不开心')):
        return next(s for s in found if s['id']=='W05')
    if 'W05' in ids or ('W10' in ids and any(k in t for k in NEG)):
        return None
    if ids=={'W01','W06'}:
        return next(s for s in found if s['id']=='W06')
    return found[0] if len(found)==1 else None

def sample(message,history,mode):
    if mode=='只倾听':
        return '嗯，我在听。你可以慢慢说。' if not history else '我在听。话说到这里，停一停也可以。'
    card=match(message)
    if not card and mode=='请求方法' and message.strip(' ？?。') in FOLLOWUPS:
        users=[x['content'] for x in history[-6:] if x.get('role')=='user']
        if users:
            card=match(users[-1])
    if not card:
        return None
    answer=card['help' if mode=='请求方法' else 'listen']
    if any(t.get('role')=='assistant' and t.get('content')==answer for t in history[-6:]):
        return '这件事还在你心里。你可以接着说。'
    return answer
