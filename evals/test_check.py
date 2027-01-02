"""Tests for the scripts/check template (bash, and PowerShell when available)."""
import os, shutil, subprocess, tempfile, unittest
from pathlib import Path

T = Path(__file__).resolve().parents[1] / 'skills/architecture-guardrails/templates/project'
RUNNERS = []
if os.name != 'nt' and shutil.which('bash'):
    RUNNERS.append(['bash', 'scripts/check'])
PWSH = shutil.which('pwsh') or shutil.which('powershell')
if PWSH:
    RUNNERS.append([PWSH, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', 'scripts/check.ps1'])


class Check(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory(); self.addCleanup(td.cleanup)
        self.r = Path(td.name)
        shutil.copytree(T, self.r, dirs_exist_ok=True)
        self.conf = {'TIER': 'demo', 'RUN_CMD': 'echo run', 'TEST_CMD': 'echo ok'}
        self.w('README.md', '# App\n\nStatus: demo\n\n`echo run` `echo ok`\n')
        self.w('.gitignore', '.env\n'); self.w('.env.example', 'A=1\n')
        self.git('init', '-q'); self.commit()

    def git(self, *a):
        subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', *a], cwd=self.r, check=True, capture_output=True)

    def commit(self):
        self.git('add', '-A'); self.git('commit', '-qm', 'x', '--allow-empty')

    def w(self, f, s):
        p = self.r / f; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding='utf8')

    def run_all(self, code, *expect, absent=()):
        self.w('scripts/check.conf', ''.join(f'{k}={v}\n' for k, v in self.conf.items()))
        env = {k: v for k, v in os.environ.items() if k != 'CI'}
        for cmd in RUNNERS:
            r = subprocess.run(cmd, cwd=self.r, capture_output=True, text=True, encoding='utf8', errors='replace', env=env)
            out = ' '.join(r.stdout.split())
            self.assertEqual(r.returncode, code, f'{cmd[0]}: {r.stdout}{r.stderr}')
            for e in expect: self.assertIn(e, out, cmd[0])
            for e in absent: self.assertNotIn(e, out, cmd[0])

    def test_baseline(self):
        self.run_all(0, 'RESULT: PASS', 'M-09 MUST N/A')

    def test_no_config(self):
        (self.r / '.env.example').unlink()
        self.run_all(1, 'M-03 MUST FAIL')
        self.conf['CONFIG'] = 'none'
        self.run_all(0)

    def test_waiver_expiry(self):
        self.w('a.js', 'try { x() } catch (e) {}\n')
        row = '| W-001 | 2020-01-01 | ok | M-05 | r | r | {} | | {} |\n'
        self.w('docs/WAIVERS.md', row.format('2999-01-01', 'active'))
        self.run_all(0, 'M-05 MUST WAIVED')
        self.w('docs/WAIVERS.md', row.format('2999-01-01', '\u6709\u6548'))
        self.run_all(0, 'M-05 MUST WAIVED')
        self.w('docs/WAIVERS.md', row.format('2020-02-01', 'active'))
        self.run_all(1, 'expired waivers ignored', 'M-05 MUST FAIL')

    def test_observe_and_scope(self):
        self.w('legacy/a.js', 'try { x() } catch (e) {}\n')
        self.conf['OBSERVE'] = 'M-05'
        self.run_all(0, 'observe mode')
        self.conf.update(OBSERVE='', SCOPE='src/')
        self.run_all(0, 'M-05 MUST PASS')

    def test_gradle(self):
        self.w('build.gradle.kts', 'dependencies { implementation("a:b:1.2.3") }\n')
        self.run_all(0, 'no dynamic JVM versions')
        self.w('gradle.lockfile', 'a:b:1.2.3=x\n')
        self.run_all(0, 'JVM dependencies locked')
        self.w('app/build.gradle.kts', 'dependencies { implementation("a:b:1.+") }\n')
        self.run_all(1, 'dynamic JVM dependency')

    def test_shipped_modules(self):
        self.conf['SHIPPED_MODULES'] = 'app'
        self.run_all(1, 'TEST_CMD_APP')
        self.conf['TEST_CMD_APP'] = 'echo app'
        self.run_all(0, 'app:')

    def test_docs_size(self):
        self.w('AGENTS.md', 'x' * 50); self.conf['DOCS_MAX_BYTES'] = '10'
        self.run_all(0, 'M-12 SHOULD WARN')

    def test_budgets(self):
        self.w('out/a.bin', 'x' * 30); self.w('out/sub/b.bin', 'x' * 30)
        self.conf['SIZE_BUDGETS'] = 'out/a.bin:30 out:100'
        self.run_all(0, 'SIZE SHOULD PASS out is 60 of 100 bytes')
        self.conf['SIZE_BUDGETS'] = 'out:50'
        self.run_all(0, 'SIZE SHOULD WARN')
        self.conf['BUDGET_LEVEL'] = 'MUST'
        self.run_all(1, 'SIZE MUST FAIL')
        self.conf['SIZE_BUDGETS'] = 'missing:50'
        self.run_all(1, 'missing not found')
        self.conf.update(SIZE_BUDGETS='', PERF_CMD='exit 3')
        self.run_all(1, 'PERF MUST FAIL')
