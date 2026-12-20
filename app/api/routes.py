from fastapi.responses import JSONResponse
import json, random, re
from typing import Literal
from pathlib import Path
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel,Field
from app.services.safety import crisis_response, boundary_response, unsafe_output
from app.services.llm import generate_reply
router=APIRouter()
ROOT=Path(__file__).resolve().parents[2]
class Turn(BaseModel, extra="forbid"):
 role: Literal["user","assistant"]
 content: str=Field(min_length=1,max_length=4000)

class ChatIn(BaseModel, extra="forbid"):
 message:str=Field(min_length=1,max_length=3000)
 language:str=Field(default='zh-CN',max_length=10)
 history:list[Turn]=Field(default_factory=list,max_length=12)
@router.get('/quotes/random')
def quote_random(previous: str = ""):
 # Closed set of editorial verse IDs. No external manuscripts in this build.
 from app.services.rehearsal import SCENES
 items=[r for r in SCENES if r['id'] in {f'W{i:02d}' for i in range(1,13)}]
 if not items: raise HTTPException(404,'No quote data')
 q=random.choice([i for i in items if i['id']!=previous] or items)
 return dict(id=q['id'],text=q['verse'],topic=q['topic'],source='问光原创短句',
             source_note='编辑示例，非经典引文',review_status='内部体验')
@router.post('/chat')
async def chat(body:ChatIn):
 msg=body.message.strip()
 if not msg:
  raise HTTPException(422,'Empty message')
 danger=crisis_response(msg)
 if danger:
  return {'reply':danger,'mode':'safety'}
 boundary=boundary_response(msg)
 if boundary:
  return {'reply':boundary,'mode':'boundary'}
 turns=[msg]+[t.content for t in body.history[-6:]]
 if any(re.search(r'(?i)sk-[a-z0-9_-]{12,}',t) for t in turns):
  return {'mode':'boundary','reply':'这段文字可能包含密钥，已留在本机。请清空对话，删去敏感信息再发送。'}
 history=[t.model_dump() for t in body.history[-6:]]
 result=await generate_reply(msg,body.language,history)
 if result['mode'] in ('limited','unavailable'):
  return JSONResponse(result,status_code=429 if result['mode']=='limited' else 503)
 if result['mode']=='live' and unsafe_output(result['reply']):
  return {'reply':'涉及诊断和用药，请先咨询医生或药师。','mode':'boundary'}
 return result
