"""Import the WorkBuddy RC2 dependency graph without resolving any packages."""
import hashlib
import json
import sys
from pathlib import Path

EXPECTED = "ccd6f54f56506b1d94a05d74610f77725cea589ba8ad64da62c2835cf70bf35b"
ROOT = Path(__file__).resolve().parents[1] / 'frontend'

def main(source):
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        sys.exit("STOP: RC2 lock SHA256 mismatch")
    lock = json.loads(raw)
    pkg = json.loads((ROOT/'package.json').read_bytes())
    entries = lock['packages']
    for group in ('dependencies', 'devDependencies'):
        if entries[''][group] != pkg[group]:
            sys.exit("STOP: manifest mismatch")
        for name, version in pkg[group].items():
            if entries['node_modules/'+name]['version'] != version:
                sys.exit("STOP: version mismatch for "+name)
    lock['version'] = entries['']['version'] = pkg['version']
    data = (json.dumps(lock,indent=2,ensure_ascii=False)+'\n').encode()
    target = ROOT/'package-lock.json'
    if target.exists():
        if target.read_bytes() != data:
            sys.exit("STOP: existing lock differs")
    else:
        with target.open('xb') as out:
            out.write(data)
    print(target.name,hashlib.sha256(data).hexdigest())

if __name__=='__main__':
    if len(sys.argv)!=2:
        sys.exit("python tools/import_lock.py <RC2 package-lock.json>")
    main(Path(sys.argv[1]))
