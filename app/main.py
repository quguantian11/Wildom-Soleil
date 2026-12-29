from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from app.api.routes import router
ROOT=Path(__file__).resolve().parents[1]
app=FastAPI(title='问光 Wildom Soleil API',version='3.3.0-alpha.2')
@app.get('/api/status')
def status():
 import os
 from app.services import llm
 return {'live':bool(os.getenv('WISDOM_LIVE')=='1' and (llm.local_key or os.getenv('LLM_API_KEY')) and os.getenv('LLM_MODEL') and os.getenv('LLM_BASE_URL'))}
app.include_router(router,prefix='/api')
@app.get('/api/health')
def health(): return {'status':'ok','version':'3.3.0-alpha.2'}
DIST=ROOT/'frontend_dist'
if not DIST.exists():
 DIST=ROOT/'frontend'/'dist'
if DIST.exists():
 app.mount('/assets',StaticFiles(directory=DIST/'assets'),name='assets')
 @app.get('/')
 def index(): return FileResponse(DIST/'index.html')
else:
 @app.get('/')
 def index(): return {'message':'Frontend not built. Run npm run build in frontend.'}

@app.exception_handler(RequestValidationError)
async def validation_error(request, exc):
    return JSONResponse({"detail":"请求格式或长度不符合要求"}, status_code=422)
