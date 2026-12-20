"""Resolve direct dependencies from the verified WorkBuddy snapshot only."""
import hashlib
import json
from pathlib import Path
import re
import sys

EXPECTED = "4ff4496a0b82bf32af21e91b5a9799e84f969294cddce5a459b454bd719a29f7"
ROOT = Path(__file__).resolve().parents[1] / 'frontend'

def resolve(pkg, lock):
    if lock.get("lockfileVersion") not in (2, 3):
        raise ValueError("Unsupported npm lock")
    entries = lock["packages"]
    for group in ("dependencies", "devDependencies"):
        if pkg[group] != entries[""][group]:
            raise ValueError("RC1 manifest does not match lock")
        for name in pkg[group]:
            version = entries["node_modules/" + name]["version"]
            if not re.fullmatch(r'\d+\.\d+\.\d+(?:-[\w.-]+)?(?:\+[\w.-]+)?',version):
                raise ValueError("Invalid version for " + name)
            pkg[group][name] = entries[""][group][name] = version
    return pkg, lock

def main(source):
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != EXPECTED:
        sys.exit("STOP: SHA256 mismatch. No changes.")
    pkg, lock = resolve(json.loads((ROOT/"package.rc1.json").read_text('utf8')),json.loads(raw))
    targets = {ROOT/"package.json":pkg,ROOT/"package-lock.json":lock}
    outputs = {p:(json.dumps(data,indent=2,ensure_ascii=False)+'\n').encode() for p,data in targets.items()}
    for p, data in outputs.items():
        if p.exists() and p.read_bytes() != data:
            sys.exit("STOP: target differs. Use fresh RC2 directory.")
    for p,data in outputs.items():
        if not p.exists():
            p.write_bytes(data)
        print(p.name,hashlib.sha256(data).hexdigest())
    for group in ('dependencies','devDependencies'):
        print(pkg[group])

if __name__ == '__main__':
    if len(sys.argv)!=2:
        sys.exit("python tools/pin.py <RC1 lockfile>")
    main(Path(sys.argv[1]))
