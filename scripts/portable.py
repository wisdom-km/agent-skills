"""Stage a reviewed selection. Only explicit identifiers enter the planner."""
import argparse
import html
import json
import posixpath
import re
import sys
from pathlib import Path

LIB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LIB / 'scripts'))
from sync_files import apply, blob, digest, encode, plain, require

ORCH = 'skill-orchestrator'
ESS = 'project-essentials'
LOCK = '.agents/skill-lock.json'
PLAN = '.agents/skill-selection.json'
MAPS = ['SKILL_MAP.md', 'SKILL_MAP.html']
RULES = ['AGENTS.md', 'CLAUDE.md']
RISK = {'model_action': 'ai-action-safety', 'recovery': 'data-recovery-drill',
        'live_eval': 'real-model-evaluation'}
SHARED = ['NAVIGATION.md', 'docs/five-checks.md']
BLOCK = '<!-- wisdom-km:start -->'
END = '<!-- wisdom-km:end -->'
LINK = re.compile(r'\]\(([^)\s#]+)')
OBSOLETE = re.compile(r'\.agents/skills/([a-z0-9-]+)/((?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+)')


def linked(key, data):
    """Skills that a bundled Markdown file links to with a relative path."""
    found = set()
    if key.endswith('.md'):
        for target in LINK.findall(data.decode('utf8')):
            if '://' in target:
                continue
            parts = posixpath.normpath(posixpath.join(posixpath.dirname(key), target)).split('/')
            if len(parts) > 2 and parts[0] == 'skills':
                found.add(parts[1])
    return found


def closure(chosen, manifest, catalog):
    """Add every skill the selection links to, so a partial install has no broken links."""
    done, todo = set(), set(chosen)
    while todo:
        name = todo.pop()
        done.add(name)
        for key in manifest:
            if key.startswith(f'skills/{name}/') and key.endswith('.md'):
                todo |= (linked(key, source(key, manifest)) & catalog.keys()) - done
    return done


def obsolete(key):
    m = OBSOLETE.fullmatch(key)
    return bool(m) and not any(part in ('.', '..') for part in key.split('/'))


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'Duplicate keys')
    return obj


def parse(data):
    return json.loads(data.decode('utf-8-sig'), object_pairs_hook=unique)


def canon(data):
    return data.replace(b'\r\n', b'\n') if data is not None else None


def source(key, manifest):
    p = plain(LIB / key)
    require(p.is_relative_to(LIB), 'Outside library')
    data = blob(p).replace(b'\r\n', b'\n')
    require(digest(data) == manifest[key], f'Unreviewed change: {key}')
    return data


def text(s):
    require(isinstance(s, str) and 0 < len(s.strip()) <= 240 and s.isprintable(), 'Short plain text required')
    return s


def validate(plan, catalog):
    require(isinstance(plan, dict) and set(plan) in (
        {'stage','selected','risks'}, {'stage','selected','risks','evidence'}), 'Invalid plan')
    text(plan['stage'])
    chosen, risks = plan['selected'], plan['risks']
    require(isinstance(chosen, dict) and chosen and chosen.keys() <= catalog.keys(), 'Unknown or empty selection')
    for value in chosen.values():
        text(value)
    require(isinstance(risks, list) and set(risks) <= RISK.keys(), 'Invalid risk')
    require(all(RISK[x] in chosen for x in risks), 'Missing specialist for declared risk')
    require(isinstance(plan.get('evidence', []), list), 'Invalid evidence')


def maps(history, ids):
    rows = {}
    states = {'read': 'read', 'executed': 'executed', 'verified': 'verified'}
    phase = None
    for record in history:
        event = record['plan']
        revision = (record['bundle'], event['stage'])
        if phase != revision:
            rows.clear()
            phase = revision
        for name in event['selected']:
            rows.setdefault(name, ['selected', []])
        for entry in event.get('evidence', []):
            require(set(entry) == {'id','state','proof'}, 'Invalid evidence fields')
            name, state = entry['id'], entry['state']
            require(name in rows and state in states, 'Unknown evidence')
            label, proofs = rows[name]
            order = ['selected', *states.values()]
            require(order.index(states[state]) == order.index(label)+1, 'Evidence must advance one step')
            proofs.append(states[state] + ' · ' + text(entry['proof']))
            rows[name][0] = states[state]
    tag = digest(encode(history))[:16]
    title = 'Skill usage map · ' + tag
    md = ['# ' + title, '', 'Record: ' + tag, '', 'History: `.agents/skill-selection.json`.', '',
          '| Skill | State | Evidence |', '| --- | --- | --- |']
    page = ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">',
            '<title>' + title + '</title><style>body{font:16px/1.7 system-ui;max-width:55em;margin:5%;color:#143341}'
            'td,th{padding:12px;text-align:left;overflow-wrap:anywhere;border-bottom:1px solid #ccdadd}</style>',
            '<h1>' + title + '</h1><p>History: .agents/skill-selection.json</p>',
            '<table><tr><th>Skill</th><th>State</th><th>Evidence</th></tr>']
    for n in sorted(ids):
        status, proofs = rows.get(n, ['available', []])
        proof = ' / '.join(proofs)
        clean = ''.join(ch if ch.isalnum() or ch.isspace() else f'&#{ord(ch)};' for ch in proof)
        md.append(f'| {n} | {status} | {clean} |')
        page.append(f'<tr><td>{n}</td><td>{status}</td><td>{html.escape(proof)}</td></tr>')
    page.append('</table></html>')
    return dict(zip(MAPS, [('\n'.join(x)+'\n').encode() for x in (md, page)]))


def block(data):
    raw = data.decode()
    require(raw.count(BLOCK)==raw.count(END)==1 and raw.index(BLOCK)<raw.index(END), 'Check rule markers')
    return digest(canon(raw[raw.index(BLOCK):raw.index(END)+len(END)].encode()))


def instruction(previous, body, managed, extend):
    raw = (previous or b'').decode()
    tail = '\n'
    if managed:
        require(block(previous) == managed, 'Rule block edited')
        tail = raw.split(END)[1]
        raw = raw.split(BLOCK)[0]
    else:
        require(BLOCK not in raw and END not in raw and (previous is None or extend), 'Review existing rules first')
        if raw:
            raw += '\r\n\r\n' if '\r\n' in raw else '\n\n'
    suffix = BLOCK + '\n' + body.rstrip() + '\n' + END
    if previous and b'\r\n' in previous:
        suffix = suffix.replace('\n','\r\n')
    return (raw + suffix + (tail if managed else ('\r\n' if '\r\n' in raw else tail))).encode()


def prepare(root, args):
    plain(root)
    require(not set(part.casefold() for part in root.parts) &
            {'.codex','.agents','.claude','.cursor','.grok','.git'}, 'Host or VCS metadata folder')
    for parent in root.parents:
        if parent == Path.home():
            break
        require(not (parent / '.git').exists() or (root / '.git').exists(), 'Check nested project root')
    require(root.is_absolute() and root == Path.cwd() and root != root.parent, 'Run in the exact project root')
    require(root != Path.home() and not root.is_relative_to(LIB) and not LIB.is_relative_to(root)
            and not root.is_relative_to(Path.home()/'.agents'), 'Not a consumer root')
    require(blob(root/'.wkm-syncing') is None, 'Incomplete sync. Review recovery manifest')
    require(blob(root/'AGENTS.override.md') is None, 'Inspect overriding instructions')
    manifest = parse(blob(LIB/'bundle.json'))
    release = digest(encode(manifest))
    for key in ['scripts/sync_files.py','scripts/portable.py']:
        source(key, manifest)
    catalog = parse(source(f'skills/{ORCH}/SKILL_CATALOG.json', manifest))
    raw = blob(root/LOCK)
    current = parse(raw) if raw is not None else None
    previous = {}
    history = []
    with_map = not getattr(args, 'no_map', False)
    if raw is not None:
        require(isinstance(current, dict) and set(current)=={'format','files','bundle','rules'}
                and set(current['rules'])==set(RULES) and all(current['rules'].values())
                and type(current['format']) is int and isinstance(current['files'],dict)
                and isinstance(current['bundle'],str) and len(current['bundle'])==64, 'Invalid lock')
        with_map = any(m in current['files'] for m in MAPS)
        required = set(RULES+(MAPS if with_map else [])+[PLAN]+['.agents/'+x for x in SHARED]+
                       [f'.agents/skills/{n}/SKILL.md' for n in (ORCH,ESS)])
        require(required <= current['files'].keys(), 'Incomplete lock')
        require(current['format'] == 1, 'Unknown lock')
        require(current['bundle'] == release or (args.upgrade and not args.verify), 'Different version. Review upgrade')
        previous = current['files']
        allowed = {'.agents/'+k for k in manifest if k.startswith('skills/') or k in SHARED}
        extra = previous.keys() - (allowed | set(RULES+MAPS+[PLAN]))
        require(not extra or (args.upgrade and not args.verify and current['bundle'] != release
                              and all(obsolete(k) for k in extra)), 'Unrecognized lock paths')
        for k, h in previous.items():
            if k in RULES:
                # Only the managed block is ours; the rest of the file belongs to the project.
                data = blob(root/k)
                require(data is not None, 'Local change: '+k)
                require(block(data) == current['rules'][k], 'Rule block edited: '+k)
            else:
                require(h and digest(canon(blob(root/k))) == h, 'Local change: '+k)
        history = parse(blob(root/PLAN))
        require(isinstance(history, list) and history, 'Missing history')
        for r in history:
            require(set(r)=={'bundle','plan'} and isinstance(r['bundle'],str), 'Invalid record')
            validate(r['plan'], catalog)
        require(history[-1]['bundle'] == current['bundle'], 'History mismatch')
    if args.verify:
        require(current is not None, 'No installation')
    else:
        require(args.plan, 'Need --plan or --verify')
        data = sys.stdin.buffer.read() if args.plan == '-' else blob(Path(args.plan))
        event = parse(data)
        validate(event, catalog)
        record = dict(bundle=release, plan=event)
        if not history or history[-1] != record:
            history.append(record)
    chosen = closure({ORCH, ESS} | {n for e in history for n in e['plan']['selected']}, manifest, catalog)
    rendered = maps(history, chosen)  # always validates evidence
    new = {PLAN:encode(history), **(rendered if with_map else {})}
    for n in chosen:
        folder = plain(root/'.agents/skills'/n)
        prefix = '.agents/skills/'+n+'/'
        if folder.exists():
            owned = {k for k in previous if k.startswith(prefix)}
            require(owned and folder.is_dir(), 'Unmanaged skill: '+n)
            for p in folder.rglob('*'):
                plain(p)
                require(p.is_dir() or p.relative_to(root).as_posix() in owned, 'Unknown local file')
        require('skills/'+n+'/SKILL.md' in manifest, 'Missing skill')
    for k in manifest:
        if k in SHARED or (k.startswith('skills/') and k.split('/')[1] in chosen):
            new['.agents/'+k] = source(k, manifest)
    entry = new[f'.agents/skills/{ORCH}/references/start.md'].decode().replace('{ROOT}', '.agents')
    for k in RULES:
        new[k] = instruction(blob(root/k), entry if k == RULES[0] else '@AGENTS.md',
                             current['rules'][k] if current else None, args.extend_rules)
    removed = sorted(previous.keys() - new.keys())
    require(not removed or (args.upgrade and all(obsolete(k) for k in removed)), 'Migration would remove files')
    # Rule files are pinned by their managed block only.
    files = {k:(block(v) if k in RULES else digest(canon(v))) for k,v in new.items()}
    new[LOCK] = encode(dict(format=1,bundle=release,rules={k:block(new[k]) for k in RULES},files=files))
    for k in removed:
        new[k] = None
    old = {k:blob(root/k) for k in new}
    require(old[LOCK] == raw, 'Concurrent update')
    for k, v in old.items():
        if k in previous:
            if k in RULES:
                require(v is not None and block(v) == current['rules'][k], 'Changed during preview')
            else:
                require(digest(canon(v))==previous[k], 'Changed during preview')
        elif k not in RULES+[LOCK]:
            require(v is None, 'Unmanaged file: '+k)
    for k, v in old.items():
        if canon(new[k]) == canon(v):
            new[k] = v
    return old, new


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--plan')
    parser.add_argument('--apply')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--upgrade', action='store_true')
    parser.add_argument('--extend-rules', action='store_true')
    parser.add_argument('--no-map', action='store_true')
    a = parser.parse_args()
    require(not a.verify or not (a.plan or a.apply or a.upgrade or a.extend_rules), 'Verify only')
    old, new = prepare(a.root, a)
    changes = {k:[digest(old[k]),digest(v)] for k,v in new.items() if v!=old[k]}
    token = digest(encode([str(a.root), digest(old[LOCK]), digest(new[LOCK]), {k:digest(v) for k,v in old.items()}, changes]))
    if a.verify:
        require(not changes, 'Installation differs')
        print('Verified',len(new))
    elif not a.apply:
        print(json.dumps({'changes':sorted(changes),'preview':token}))
    else:
        require(token==a.apply, 'Stale preview')
        def check():
            for key, value in new.items():
                require(blob(a.root/key)==value, 'Readback failed: '+key)
        apply(a.root, old, new, check)
        print('Applied',len(changes))


if __name__ == '__main__':
    main()
