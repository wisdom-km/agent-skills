"""Maintainer only. Freeze approved text assets, excluding untracked files."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
ids = json.loads((root / 'skills/skill-orchestrator/SKILL_CATALOG.json').read_text(encoding='utf8'))
paths = ['NAVIGATION.md', 'docs/five-checks.md', 'scripts/portable.py', 'scripts/sync_files.py',
         'scripts/check-routing.ps1', 'evals/routing.json', *('skills/' + n for n in ids)]
files = subprocess.check_output(['git', 'ls-files', '-z', '--', *paths], cwd=root).decode().split('\0')
manifest = {}
for key in sorted(filter(None, files)):
    src = root / key
    if src.is_symlink() or not src.is_file():
        raise SystemExit(key)
    manifest[key] = hashlib.sha256(src.read_bytes().replace(b'\r\n', b'\n')).hexdigest()
for n in ids:
    if 'skills/' + n + '/SKILL.md' not in manifest:
        raise SystemExit('Stage the reviewed files before building')
text = json.dumps(manifest, sort_keys=True, indent=2) + '\n'
dest = root / 'bundle.json'
if sys.argv[1:] == ['--write']:
    dest.write_bytes(text.encode())
elif dest.read_text(encoding='utf8') != text:
    raise SystemExit('Stale manifest')
print(len(manifest), 'pinned files')
