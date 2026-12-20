from httpx import HTTPStatusError
import asyncio
from app.services.budget import reserve_test_call
import os,httpx
from app.services.voice import system, demo, plain
local_key: str | None = None
async def generate_reply(message,language,history):
 key=local_key or os.getenv('LLM_API_KEY'); base=os.getenv('LLM_BASE_URL','').rstrip('/'); model=os.getenv('LLM_MODEL')
 if os.getenv("WISDOM_LIVE") != "1" or not (key and base.startswith("https://") and model):
  return {'reply':demo(message,history),'mode':'demo'}
 decision = await asyncio.to_thread(reserve_test_call)
 if decision == "limited":
  return {"mode":"limited","reply":"这段时间的对话次数已达上限，请稍后再试。"}
 if decision != "allow":
  return {"mode":"unavailable","reply":"本机测试额度已用完，或暂时无法核对额度。你仍可以查看安心偈语。"}
 messages=[{'role':'system','content':system(language,message,history)}]
 for item in history[-6:]:
  if item.get('role') in ('user','assistant') and isinstance(item.get('content'),str):
   messages.append({'role':item['role'],'content':item['content'][-1000:]})
 messages.append({'role':'user','content':message})
 payload={'model':model,'messages':messages,'temperature':0.5,'max_tokens':300}
 if model == 'qwen3.7-plus':
  payload['enable_thinking']=False
 try:
  async with httpx.AsyncClient(timeout=15,trust_env=False) as c:
   r=await c.post(base+'/chat/completions',headers={'Authorization':f'Bearer {key}'},json=payload)
   r.raise_for_status()
   choice=r.json()['choices'][0]
   if choice.get('finish_reason') not in (None,'stop'):
    raise ValueError('incomplete')
   reply=plain(choice['message']['content']).replace(key,'[已隐藏]')
   if not reply: raise ValueError('empty')
   return {'reply':reply,'mode':'live'}
 except HTTPStatusError as exc:
  code=exc.response.status_code
  tip={401:'密钥校验失败。请关闭本地服务，核对北京空间的专用密钥。',403:'服务拒绝了请求。请核对模型权限与免费额度。',429:'模型暂时繁忙，请稍后再试。'}
  return {'mode':'fallback','reply':tip.get(code,'暂时无法取得模型回复，请稍后再试。')}
 except Exception:
  return {'reply':'刚才连接有些不稳定。我们可以稍后再试；你刚才说的事情也值得被认真听见。','mode':'fallback'}
