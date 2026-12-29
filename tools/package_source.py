"""Build the compatibility download using only reviewed, staged public files."""
import argparse
import io
from pathlib import Path, PurePosixPath
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "WISDOM-Community.zip"
PREFIX = "Wildom-Soleil/"
ALLOWED = {".md", ".py", ".json", ".js", ".mjs", ".ts", ".tsx", ".css", ".html",
           ".svg", ".bat", ".ini"}
SPECIAL = {".dockerignore", ".env.example", ".gitignore", "LICENSE",
           "requirements.txt", "local-requirements.txt"}
BLOCKED = {"review", "private", "upload", "data", "node_modules", "dist", ".venv"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def sources():
    result = {}
    for entry in git("ls-files", "--stage", "-z").split(b"\0"):
        if not entry:
            continue
        meta, path = entry.decode().split("\t", 1)
        mode, oid, stage = meta.split()
        if path == OUT.name:
            continue
        item = PurePosixPath(path)
        if (mode != "100644" or stage != "0" or BLOCKED.intersection(item.parts)
                or item.is_absolute() or ".." in item.parts or "\\" in path
                or (path not in SPECIAL and item.suffix not in ALLOWED)
                or ".local." in path):
            raise SystemExit("Review staged path: " + path)
        blob = git("cat-file", "blob", oid)
        if (len(blob) > 2_000_000 or b"\x00" in blob or
                re.search(rb"(?i)(?:sk-[a-z0-9_-]{20,}|gh[pousr]_[a-z0-9]{25,}|github_pat_[a-z0-9_]{20,}|ws-[a-z0-9]{14,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|libfile\x5f|[?&]sharecode=)", blob)):
            raise SystemExit("Manual content review required: " + path)
        blob.decode("utf-8-sig")
        result[PREFIX + path] = blob
    return result


def package():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = sources()
    if not args.check:
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w") as z:
            for name, content in sorted(expected.items()):
                info = zipfile.ZipInfo(name, date_time=(2026, 12, 29, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, content, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        OUT.write_bytes(output.getvalue())
    with zipfile.ZipFile(OUT) as z:
        if sorted(z.namelist()) != sorted(expected) or any(
                z.read(name) != data for name, data in expected.items()):
            raise SystemExit("Archive differs from the Git index")
    print(f"Verified {len(expected)} source files in {OUT.name}")


if __name__ == "__main__":
    package()
