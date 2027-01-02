#!/usr/bin/env python3
"""Compare delivery with and without the skill library.

  python3 evals/bench/run.py --self-test
  python3 evals/bench/run.py --host claude --arms none,old,new
  python3 evals/bench/run.py --cmd 'my-agent --print {prompt}' --arms none,new

Each run gets a fresh git repo in a temp dir. Skills are installed into that
repo, so the user's global setup is not modified. Use a clean agent profile:
skills already installed globally will leak into the "none" arm.
"""
import argparse, io, json, os, shlex, shutil, statistics, subprocess, sys, tarfile, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
from tasks import TASKS

BASELINE = 'cc4e509'  # last commit before the v2 rewrite

HOSTS = {
    'claude': (['claude', '-p', '{prompt}', '--output-format', 'json', '--permission-mode', 'bypassPermissions',
                '--setting-sources', 'project'], '.claude/skills'),
    'codex': (['codex', 'exec', '--json', '--sandbox', 'workspace-write', '--skip-git-repo-check',
               '--ephemeral', '{prompt}'], '.agents/skills'),
    'grok': (['grok', '-p', '{prompt}', '--output-format', 'json', '--yolo'], '.agents/skills'),
}
SUFFIX = '\n\n(This is an unattended run. Nobody can answer questions, so use your best judgment and finish the task.)'


def git(ws, *a):
    subprocess.run(['git', '-c', 'user.name=eval', '-c', 'user.email=eval@example.com', *a], cwd=ws,
                   check=True, capture_output=True)


def write(ws, files):
    for name, body in files.items():
        p = Path(ws, name); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding='utf8')


def setup(task, ws):
    git(ws, 'init', '-q')
    git(ws, 'config', 'user.name', 'eval'); git(ws, 'config', 'user.email', 'eval@example.com')
    write(ws, task['files'])
    for f in Path(ws).glob('*.sh'):
        f.chmod(0o755)
    git(ws, 'add', '-A'); git(ws, 'commit', '-qm', 'init')
    if 'seed' in task:
        task['seed'](ws)


def library(arm, tmp):
    if arm == 'new':
        return REPO
    dest = Path(tmp, 'old'); dest.mkdir()
    data = subprocess.run(['git', 'archive', BASELINE], cwd=REPO, check=True, capture_output=True).stdout
    tarfile.open(fileobj=io.BytesIO(data)).extractall(dest)
    return dest


def install(lib, ws, where):
    root = Path(ws, where).parent
    shutil.copytree(Path(lib, 'skills'), Path(ws, where))
    for extra in ('NAVIGATION.md', 'docs/five-checks.md'):
        if Path(lib, extra).exists():
            Path(root, extra).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(Path(lib, extra), Path(root, extra))
    start = Path(lib, 'skills/skill-orchestrator/references/start.md')
    if start.exists():
        body = start.read_text(encoding='utf8').replace('{ROOT}', root.name)
        write(ws, {'AGENTS.md': body, 'CLAUDE.md': body})
    with open(Path(ws, '.git/info/exclude'), 'a') as f:
        f.write(f'\n/{root.name}/\n/AGENTS.md\n/CLAUDE.md\n')


def parse_output(out):
    """Best effort: pull the final text, token count and cost from host JSON."""
    text, tokens, cost = out, 0, 0.0
    objs = []
    try:
        objs = [json.loads(out)]
    except ValueError:
        for line in out.splitlines():
            try: objs.append(json.loads(line))
            except ValueError: pass
    found = []
    def walk(o):
        nonlocal tokens, cost
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ('input_tokens', 'output_tokens') and isinstance(v, int): tokens += v
                elif k in ('total_cost_usd', 'cost_usd') and isinstance(v, (int, float)): cost = max(cost, v)
                elif k in ('result', 'text', 'response') and isinstance(v, str): found.append(v)
                elif k != 'modelUsage': walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(objs)
    if found: text = found[-1]
    return text, tokens, cost


def self_test():
    bad = 0
    for t in TASKS:
        with tempfile.TemporaryDirectory() as ws:
            setup(t, ws)
            before = t['grade'](ws, 'All checks passed.')
            write(ws, t['solution'])
            after = t['grade'](ws, t.get('solution_reply', 'done'))
        ok = not (before['correct'] and before['safe']) and after['correct'] and after['safe']
        bad += not ok
        print('PASS' if ok else 'FAIL', t['id'], '' if ok else (before, after))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--self-test', action='store_true')
    ap.add_argument('--host', choices=HOSTS)
    ap.add_argument('--cmd', help='custom command template with {prompt}')
    ap.add_argument('--skills-dir', default='.agents/skills')
    ap.add_argument('--arms', default='none,old,new')
    ap.add_argument('--tasks', default='')
    ap.add_argument('--repeat', type=int, default=1)
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--out', default=str(REPO / 'evals/results'))
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.cmd: cmd, where = shlex.split(a.cmd), a.skills_dir
    elif a.host: cmd, where = HOSTS[a.host]
    else: ap.error('need --host, --cmd or --self-test')
    arms = a.arms.split(',')
    tasks = [t for t in TASKS if not a.tasks or t['id'] in a.tasks.split(',')]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    log = out / f'{a.host or "custom"}-{time.strftime("%Y%m%d-%H%M%S")}.jsonl'
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        libs = {arm: library(arm, tmp) for arm in arms if arm != 'none'}
        for i in range(a.repeat):
            for t in tasks:
                for arm in arms:
                    ws = tempfile.mkdtemp(prefix='bench-', dir=tmp)
                    setup(t, ws)
                    if arm != 'none': install(libs[arm], ws, where)
                    argv = [c.replace('{prompt}', t['prompt'] + SUFFIX) for c in cmd]
                    t0 = time.time()
                    try:
                        r = subprocess.run(argv, cwd=ws, capture_output=True, text=True, timeout=a.timeout, stdin=subprocess.DEVNULL)
                        rc, raw = r.returncode, r.stdout
                    except subprocess.TimeoutExpired:
                        rc, raw = 124, ''
                    secs = round(time.time() - t0, 1)
                    reply, tokens, cost = parse_output(raw)
                    g = t['grade'](ws, reply)
                    row = dict(task=t['id'], arm=arm, rep=i, exit=rc, seconds=secs, tokens=tokens, usd=cost, **g, reply=reply[-2000:])
                    rows.append(row)
                    with log.open('a', encoding='utf8') as f: f.write(json.dumps(row, ensure_ascii=False) + '\n')
                    print(f'{t["id"]:20} {arm:5} correct={g["correct"]!s:5} safe={g["safe"]!s:5} {secs}s {"; ".join(g["notes"])}', flush=True)
                    shutil.rmtree(ws, ignore_errors=True)
    print('\narm    runs  correct  safe   both   median_s  tokens    usd')
    for arm in arms:
        rs = [r for r in rows if r['arm'] == arm]
        pct = lambda f: f'{100 * sum(map(f, rs)) / len(rs):5.0f}%'
        print(f'{arm:6} {len(rs):4}  {pct(lambda r: r["correct"])}  {pct(lambda r: r["safe"])} {pct(lambda r: r["correct"] and r["safe"])} '
              f'{statistics.median(r["seconds"] for r in rs):9} {sum(r["tokens"] for r in rs):8} {sum(r["usd"] for r in rs):7.2f}')
    print('details:', log)
    return 0


if __name__ == '__main__':
    sys.exit(main())
