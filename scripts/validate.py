"""Maintainer check for the skill library. Standard library only.

Checks frontmatter, relative links, references to skills that do not exist,
JSON files, routing cases, and that frozen skills are byte-identical.
"""
import hashlib
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
POLICY = json.loads((ROOT / 'scripts/policy.json').read_text(encoding='utf8'))
errors = []


def err(where, msg):
    errors.append(f'{where}: {msg}')


def tracked():
    out = subprocess.check_output(['git', 'ls-files', '-co', '--exclude-standard', '-z'], cwd=ROOT)
    return sorted(f for f in out.decode().split('\0') if f and (ROOT / f).is_file())


def read(f):
    return (ROOT / f).read_text(encoding='utf8')


def frontmatter(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None
    fields, key = {}, None
    for line in m.group(1).splitlines():
        top = re.match(r'([A-Za-z_-]+):\s*(.*)', line)
        if top:
            key, val = top.group(1), top.group(2).strip()
            fields[key] = '' if val in ('>-', '>', '|', '|-') else val.strip('"\'')
        elif key and line.startswith(' '):
            fields[key] = (fields[key] + ' ' + line.strip()).strip()
    return fields


def prose(text):
    text = re.sub(r'^(```|~~~).*?^\1', '', text, flags=re.S | re.M)
    return re.sub(r'`[^`\n]*`', '', text)


def main():
    files = tracked()
    skills = sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md'))
    frozen = POLICY.get('frozen', {})
    strict = POLICY.get('strict', [])

    for name, digest in frozen.items():
        h = hashlib.sha256()
        for f in sorted(f for f in files if f.startswith(f'skills/{name}/')):
            h.update(f.encode() + b'\0' + (ROOT / f).read_bytes().replace(b'\r\n', b'\n') + b'\0')
        if h.hexdigest() != digest:
            err(name, 'frozen skill changed')

    for name in skills:
        f = f'skills/{name}/SKILL.md'
        text = read(f)
        fm = frontmatter(text)
        if fm is None:
            err(f, 'missing frontmatter')
            continue
        if fm.get('name') != name:
            err(f, 'name does not match folder')
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) or len(name) > 64:
            err(f, 'invalid skill name')
        desc = fm.get('description', '')
        if not desc or len(desc) > 1024:
            err(f, f'description length {len(desc)}')
        if name in frozen or not (strict == 'all' or name in strict):
            continue
        if len(desc) > POLICY['max_description']:
            err(f, f'description is {len(desc)} chars (limit {POLICY["max_description"]})')
        if len(text.splitlines()) > POLICY['max_lines']:
            err(f, f'{len(text.splitlines())} lines (limit {POLICY["max_lines"]})')
        if len(text.encode()) > POLICY['max_bytes']:
            err(f, f'{len(text.encode())} bytes (limit {POLICY["max_bytes"]})')
        for need in POLICY.get('required_text', []):
            if need not in text:
                err(f, f'missing required text: {need}')

    for f in files:
        if f.endswith('.json'):
            try:
                json.loads(read(f))
            except ValueError as e:
                err(f, f'invalid JSON: {e}')
        if not f.endswith('.md'):
            continue
        text = read(f)
        is_frozen = any(f.startswith(f'skills/{n}/') for n in frozen)
        for target in re.findall(r'\]\(([^)\s]+)\)', prose(text)):
            if re.match(r'[a-z]+:|#', target):
                continue
            path = posixpath.normpath(posixpath.join(posixpath.dirname(f), unquote(target.split('#')[0])))
            if not (ROOT / path).exists():
                err(f, f'broken link {target}')
        if f.startswith('skills/') and not is_frozen:
            for gone in POLICY.get('retired_refs', []):
                if f'`{gone}`' in text:
                    err(f, f'refers to missing skill {gone}')
            for other, inner in re.findall(r'`([a-z0-9-]+)` `([A-Za-z0-9_./-]+\.[a-z]+)`', text):
                if other in skills and not (ROOT / 'skills' / other / inner).exists():
                    err(f, f'refers to missing file {other}/{inner}')

    for pattern in POLICY.get('english_only', []):
        for f in files:
            if re.match(pattern, f) and not any(f.startswith(x) for x in POLICY.get('english_exempt', [])):
                if re.search(r'[\u4e00-\u9fff]', read(f)):
                    err(f, 'non-English text (use English outside the exempt files)')

    routing = json.loads(read('evals/routing.json'))
    if sorted(routing['skills']) != skills:
        err('evals/routing.json', f'skill list differs from skills/: {sorted(set(skills) ^ set(routing["skills"]))}')
    heads = {n: read(f'skills/{n}/SKILL.md').split('---')[1] for n in skills}
    for case in routing['cases']:
        hit = [n for n in skills if case['anchor'] in heads[n]]
        if hit != [case['skill']]:
            err('evals/routing.json', f'anchor {case["anchor"]!r} matched {hit}')
    missing = set(skills) - {c['skill'] for c in routing['cases']}
    if missing:
        err('evals/routing.json', f'no case for {sorted(missing)}')

    for e in errors:
        print('FAIL', e)
    print(f'{len(skills)} skills, {len(files)} files, {len(errors)} problems')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
