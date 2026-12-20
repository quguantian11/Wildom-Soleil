"""Find a working isolated interpreter without activating it or changing PATH."""
import os,sys,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
LOG=ROOT/'web-startup.txt'
PROBE="import fastapi,pydantic,httpx,sqlite3,ssl;assert 11<=__import__('sys').version_info.minor<=13"

def stage(line):
    print(line,flush=True)
    with LOG.open('a',encoding='utf8') as f: print(line,file=f)

def candidates():
    yield ROOT/'.venv'
    yield ROOT/'.web-venv'
    for folder in [ROOT.parent, ROOT.parent.parent,Path('D:/工作/问光')]:
        for n in ('WISDOM-Start-Fix','WISDOM-Console'):
            yield folder/n/'.venv'
            yield folder/n/n/'.venv'
    yield Path('D:/工作/workbuddy/2026-12-14-21-46-28/问光_WISDOM_V3_2_RC4/WISDOM-V3.2-RC4/.venv')

def python_in(folder):
    return folder/('Scripts/python.exe' if os.name=='nt' else 'bin/python')

def usable(path):
    try:
        return path.is_file() and subprocess.run([str(path),'-I','-c',PROBE],timeout=12,
            stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode==0
    except (OSError,subprocess.TimeoutExpired):
        return False

def run(argv):
    if argv not in ([],['--check']): return 2
    os.chdir(ROOT)
    stage('W01  检查可复用的 Python 环境')
    options=[python_in(d) for d in candidates() if (d/'pyvenv.cfg').is_file()]
    options.append(Path(sys.executable))
    exe=next((p for p in dict.fromkeys(options) if usable(p)),None)
    if exe is None:
        stage('W02  未找到完整依赖，准备本目录独立环境')
        folder=ROOT/'.web-venv'
        exe=python_in(folder)
        if not exe.exists():
            subprocess.run([sys.executable,'-I','-m','venv',str(folder)],check=True,timeout=120)
        subprocess.run([str(exe),'-I','-m','pip','--isolated','--disable-pip-version-check',
                        'install','--no-input','--only-binary=:all:','--retries','1','--timeout','15',
                        '--index-url','https://pypi.org/simple','-r','local-requirements.txt'],check=True,timeout=180)
    print('Python:',exe,flush=True)
    for name in ('test_gate.py','regression.py','test_web.py','test_scenes.py'):
        stage('W03  离线检查 '+name)
        subprocess.run([str(exe),'-E','-X','utf8',name],check=True,timeout=90)
    stage('W04  离线检查通过')
    if argv:return 0
    return subprocess.run([str(exe),'-E','-X','utf8','local_web.py']).returncode

if __name__=='__main__':
    try:sys.exit(run(sys.argv[1:]))
    except (subprocess.SubprocessError,OSError) as e:
        stage('W05  上一步未完成 '+type(e).__name__)
        sys.exit(1)
    except KeyboardInterrupt:pass
