import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / 'scripts'))
import sync_files

FIRST = dict(stage="Scope", selected={"ai-action-safety":"State changes"}, risks=["model_action"])


def snapshot(p):
    return {x.relative_to(p).as_posix(): hashlib.sha256(x.read_bytes()).hexdigest()
            for x in p.rglob('*') if x.is_file()}


class Portable(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.root = Path(td.name).resolve() / 'work space'
        self.root.mkdir()
        self.lock = self.root/'.agents/skill-lock.json'

    def call(self, *args, data=FIRST, fail=False):
        request = data if isinstance(data, str) else json.dumps(data)
        result = subprocess.run([sys.executable, '-I', '-B', str(HERE/'scripts/portable.py'),
                                 '--root', str(self.root), *args], cwd=self.root, input=request.encode(),
                                capture_output=True, timeout=20)
        self.assertEqual(result.returncode == 0, not fail, result.stderr.decode(errors='replace')[-280:])
        return result.stdout.decode(errors='replace')

    def plan(self, data=FIRST, extra=()):
        return json.loads(self.call('--plan','-',*extra,data=data))

    def install(self, data=FIRST, extra=()):
        self.call('--plan','-',*extra,'--apply',self.plan(data,extra)['preview'],data=data)
        self.call('--verify')

    def test_preview_and_repeat(self):
        self.plan()
        self.assertEqual(snapshot(self.root),{})
        self.install()
        self.assertEqual(self.plan()['changes'], [])
        before = snapshot(self.root)
        self.install()
        self.assertEqual(before,snapshot(self.root))
        from portable import closure, parse
        manifest=parse((HERE/'bundle.json').read_bytes())
        catalog=parse((HERE/'skills/skill-orchestrator/SKILL_CATALOG.json').read_bytes())
        base={'project-essentials','ai-action-safety','skill-orchestrator'}
        installed=set(x.name for x in (self.root/'.agents/skills').iterdir())
        self.assertTrue(base <= installed)
        self.assertEqual(installed, closure(base, manifest, catalog))
        for file in ['AGENTS.md','CLAUDE.md','SKILL_MAP.md','SKILL_MAP.html']:
            self.assertNotIn(str(HERE), (self.root/file).read_text(encoding='utf8'))

    def test_invalid_plan(self):
        for data in [dict(FIRST,selected={'../outside':'x'}),dict(FIRST,risks=['recovery']),
                     dict(FIRST,risks=['live_eval']),dict(FIRST,risks=['unknown']),
                     dict(FIRST,selected={'unreviewed':'x'}),dict(FIRST,confirmed=True),
                     '{"stage":"x","stage":"y"}',dict(FIRST,selected={})]:
            self.call('--plan','-',data=data,fail=True)
            self.assertEqual(snapshot(self.root),{})

    def test_wrong_root(self):
        self.call('--root',str(self.root.parent),'--plan','-',fail=True)
        self.assertEqual(snapshot(self.root),{})

    def test_scope_changed(self):
        token=self.plan()['preview']
        self.call('--plan','-','--apply',token,data=dict(FIRST,stage='Later'),fail=True)
        self.assertEqual(snapshot(self.root),{})

    def test_local_preservation(self):
        p=self.root/'AGENTS.md'
        p.write_bytes(b'personal instructions')
        self.call('--plan','-',fail=True)
        self.install(extra=['--extend-rules'])
        self.assertTrue(p.read_bytes().startswith(b'personal instructions'))
        p.write_bytes(b'local changes')
        before=snapshot(self.root)
        self.call('--plan','-',fail=True)
        self.call('--verify',fail=True)
        self.assertEqual(before,snapshot(self.root))

    def test_foreign(self):
        folder=self.root/'.agents/skills/ai-action-safety'
        folder.mkdir(parents=True)
        (folder/'notes').write_bytes(b'mine')
        before=snapshot(self.root)
        self.call('--plan','-',fail=True)
        self.assertEqual(before,snapshot(self.root))

    def test_stage_and_evidence(self):
        self.install()
        self.install(dict(stage="Review",selected={'debug-with-logs':'Unknown cause'},risks=[]))
        self.assertIn('available',(self.root/'SKILL_MAP.md').read_text(encoding='utf8'))
        states=['read','executed','verified']
        def event(s):
            return dict(FIRST,evidence=[dict(id='ai-action-safety',state=s,proof='<script>fake</script>')])
        self.call('--plan','-',data=event('verified'),fail=True)
        for state in states:
            self.install(event(state))
        html=(self.root/'SKILL_MAP.html').read_text(encoding='utf8')
        self.assertNotIn('<script>',html)
        self.assertIn('verified',html)

    def test_lock_and_local_skill(self):
        self.install()
        obj=json.loads(self.lock.read_bytes())
        obj['bundle']='0'*64
        p=self.root/'.agents/skill-selection.json'
        p.write_bytes(p.read_bytes().replace(json.loads(self.lock.read_bytes())['bundle'].encode(),b'0'*64))
        obj['files']['.agents/skill-selection.json']=hashlib.sha256(p.read_bytes()).hexdigest()
        self.lock.write_text(json.dumps(obj),encoding='utf8')
        self.call('--plan','-',fail=True)
        self.install(extra=['--upgrade'])
        (self.root/'.agents/skills/ai-action-safety/SKILL.md').write_bytes(b'changed')
        self.call('--plan','-','--upgrade',fail=True)

    def test_interrupted(self):
        (self.root/'.wkm-syncing').write_bytes(b'incomplete')
        self.call('--plan','-',fail=True)

    def test_link(self):
        folder=self.root/'.agents'
        try:
            folder.symlink_to(self.root.parent, target_is_directory=True)
        except OSError:
            if os.name!='nt':
                raise
            safe_target=self.root.parent/'empty'
            safe_target.mkdir()
            import _winapi
            _winapi.CreateJunction(str(safe_target),str(folder))
        self.call('--plan','-',fail=True)

    def test_failure_in_middle(self):
        real=sync_files.replace
        def fail(path,data,previous):
            if path.name=='disk':
                raise OSError('simulated full')
            real(path,data,previous)
        a=self.root/'keep'
        a.write_bytes(b'old')
        with patch.object(sync_files,'replace',fail), self.assertRaises(OSError):
            sync_files.apply(self.root,{'keep':b'old','extra/disk':None},
                             {'keep':b'new','extra/disk':b'x'},lambda:None)
        self.assertEqual(list(self.root.iterdir()),[a])
        self.assertEqual(a.read_bytes(),b'old')

    def test_after_write(self):
        def fail():
            raise OSError('post-check')
        with self.assertRaises(OSError):
            sync_files.apply(self.root,{'new':None},{'new':b'test'},fail)
        self.assertEqual(list(self.root.iterdir()),[])

    def test_foreign_lock(self):
        self.lock.parent.mkdir()
        for value in [b'null',b'{}',b'{"format":1,"files":{},"bundle":"old"}']:
            self.lock.write_bytes(value)
            self.call('--plan','-',fail=True)
            self.assertEqual(self.lock.read_bytes(),value)

    def test_line_endings(self):
        self.install()
        for f in self.root.rglob('*'):
            if f.is_file():
                f.write_bytes(f.read_bytes().replace(b'\n', b'\r\n'))
        self.call('--verify')
        self.assertEqual(self.plan()['changes'],[])

    def test_host(self):
        for name in ['.codex','.cursor','.claude','.agents','.grok']:
            child=self.root/name/'skills'
            child.mkdir(parents=True)
            (child/'.git').mkdir()
            base=self.root
            self.root=child
            self.call('--plan','-',fail=True)
            self.root=base

    def test_extend(self):
        self.install()
        f=self.root/'AGENTS.md'
        f.write_bytes(b'User edits\r\n'+f.read_bytes())
        self.call('--verify')
        self.assertEqual(self.plan()['changes'],[])
        self.install(extra=['--extend-rules'])
        self.assertTrue(f.read_bytes().startswith(b'User edits\r\n'))

    def test_version_resets_gate(self):
        from portable import maps
        event=dict(FIRST,evidence=[dict(id='ai-action-safety',state=state,proof='old')
                                   for state in ('read','executed','verified')])
        history=[dict(plan=event,bundle='a')]
        self.assertIn('verified',maps(history,FIRST['selected'])['SKILL_MAP.md'].decode())
        history.append(dict(plan=FIRST,bundle='b'))
        self.assertNotIn('verified',maps(history,FIRST['selected'])['SKILL_MAP.md'].decode())

    def test_rule_block_conflict(self):
        self.install()
        f=self.root/'AGENTS.md'
        f.write_bytes(f.read_bytes()+b'end note')
        self.install(extra=['--extend-rules'])
        self.assertTrue(f.read_bytes().endswith(b'end note'))
        f.write_bytes(f.read_bytes().replace(b'wisdom-km:start -->',b'wisdom-km:start -->changed'))
        self.call('--plan','-','--extend-rules',fail=True)

    def test_interrupted_replace(self):
        real=sync_files.replace
        path=self.root/'original'
        path.write_bytes(b'was')
        def fail(p,d,o):
            real(p,d,o)
            if d==b'next':
                raise KeyboardInterrupt
        with patch.object(sync_files,'replace',fail),self.assertRaises(KeyboardInterrupt):
            sync_files.apply(self.root,{'original':b'was'},{'original':b'next'},lambda:None)
        self.assertEqual(path.read_bytes(),b'was')

    def test_edits_outside_block(self):
        self.install()
        f=self.root/'AGENTS.md'
        f.write_bytes(f.read_bytes()+b'\n## Mandatory items\nTier: tracer\n')
        self.call('--verify')
        self.install(dict(stage="Later",selected={'debug-with-logs':'Unknown cause'},risks=[]))
        self.assertTrue(f.read_bytes().endswith(b'Tier: tracer\n'))
        f.unlink()
        self.call('--verify',fail=True)

    def test_partial_install_has_no_broken_links(self):
        from portable import LINK
        self.install(dict(stage="Build",selected={'vibe-coding-loop':'Feature'},risks=[]))
        for md in (self.root/'.agents/skills').rglob('*.md'):
            for target in LINK.findall(md.read_text(encoding='utf8')):
                if '://' in target or not target.startswith('../'):
                    continue
                self.assertTrue((md.parent/target).resolve().exists(), f'{md}: {target}')

    def forge_obsolete(self, key, data=b'old file'):
        obj=json.loads(self.lock.read_bytes())
        p=self.root/'.agents/skill-selection.json'
        p.write_bytes(p.read_bytes().replace(obj['bundle'].encode(),b'0'*64))
        obj['bundle']='0'*64
        obj['files']['.agents/skill-selection.json']=hashlib.sha256(p.read_bytes()).hexdigest()
        obj['files'][key]=hashlib.sha256(data).hexdigest()
        self.lock.write_text(json.dumps(obj),encoding='utf8')
        return obj

    def test_upgrade_removes_obsolete_files(self):
        self.install()
        key='.agents/skills/ai-action-safety/references/retired.md'
        (self.root/key).write_bytes(b'old file')
        self.forge_obsolete(key)
        self.call('--plan','-',fail=True)
        self.assertIn(key,self.plan(extra=['--upgrade'])['changes'])
        self.assertTrue((self.root/key).exists())
        self.install(extra=['--upgrade'])
        self.assertFalse((self.root/key).exists())
        self.assertNotIn(key,json.loads(self.lock.read_bytes())['files'])

    def test_upgrade_never_removes_foreign_or_edited_files(self):
        self.install()
        (self.root/'mine.txt').write_bytes(b'old file')
        saved=(self.lock.read_bytes(),(self.root/'.agents/skill-selection.json').read_bytes())
        for key in ['mine.txt','.agents/skills/ai-action-safety/../../../mine.txt']:
            self.lock.write_bytes(saved[0]); (self.root/'.agents/skill-selection.json').write_bytes(saved[1])
            self.forge_obsolete(key)
            self.call('--plan','-','--upgrade',fail=True)
            self.assertTrue((self.root/'mine.txt').exists())
        self.lock.write_bytes(saved[0]); (self.root/'.agents/skill-selection.json').write_bytes(saved[1])
        key='.agents/skills/ai-action-safety/references/retired.md'
        (self.root/key).write_bytes(b'edited by user')
        self.forge_obsolete(key)
        self.call('--plan','-','--upgrade',fail=True)
        self.assertTrue((self.root/key).exists())

    def test_rollback_restores_removed_file(self):
        a=self.root/'gone'; a.write_bytes(b'keep me')
        def fail():
            raise OSError('post-check')
        with self.assertRaises(OSError):
            sync_files.apply(self.root,{'gone':b'keep me'},{'gone':None},fail)
        self.assertEqual(a.read_bytes(),b'keep me')

    def test_no_map(self):
        self.install(extra=['--no-map'])
        self.assertFalse((self.root/'SKILL_MAP.md').exists())
        self.install(dict(stage="Later",selected={'debug-with-logs':'x'},risks=[]))
        self.assertFalse((self.root/'SKILL_MAP.html').exists())
