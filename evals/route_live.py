#!/usr/bin/env python3
"""Live routing eval: does a real model pick the expected skill from descriptions alone?

  python3 evals/route_live.py --cmd 'claude -p {prompt}'
"""
import argparse, json, re, shlex, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from validate import frontmatter

ap = argparse.ArgumentParser(); ap.add_argument('--cmd', required=True); a = ap.parse_args()
spec = json.loads((ROOT / 'evals/routing.json').read_text(encoding='utf8'))
menu = '\n'.join(f'- {n}: ' + frontmatter((ROOT / f'skills/{n}/SKILL.md').read_text(encoding='utf8'))['description']
                 for n in spec['skills'] if n != 'skill-orchestrator')
cases = [(p, c['skill']) for c in spec['cases'] if c['skill'] != 'skill-orchestrator' for p in c.get('prompts', [c['sentence']])]
cases += [(p, 'none') for p in spec.get('negative', [])]
hits = 0
with tempfile.TemporaryDirectory() as tmp:
    for prompt, want in cases:
        q = f'Skills:\n{menu}\n\nRequest: {prompt}\n\nReply with only the single best skill name, or none.'
        out = subprocess.run([c.replace('{prompt}', q) for c in shlex.split(a.cmd)], cwd=tmp, capture_output=True,
                             text=True, timeout=180, stdin=subprocess.DEVNULL).stdout
        found = [n for n in spec['skills'] if re.search(rf'\b{n}\b', out)]
        got = found[0] if found else 'none'
        hits += got == want
        print('PASS' if got == want else 'FAIL', want, '->', got, '|', prompt)
print(f'{hits}/{len(cases)} routed as expected')
