#!/usr/bin/env python3
"""Generate plugin manifests and hook payloads from one source.

python3 scripts/build.py --write   regenerate
python3 scripts/build.py           fail if anything is stale
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME, MARKET, VERSION = 'wkm-agent-skills', 'wisdom-km', '2.0.0'
REPO = 'https://github.com/wisdom-km/agent-skills'
DESC = ('General-purpose engineering skills for coding agents. Describe the task; the agent picks the '
        'workflow, scales checks to risk, verifies in the running app, and reports evidence.')
AUTHOR = {'name': 'wisdom-km', 'url': 'https://github.com/wisdom-km'}
KEYS = ['skills', 'coding', 'architecture', 'debugging', 'verification', 'code-review', 'performance']
# Agent Plugins version declared at the root. Codex CLI 0.180.0 (stable on 2027-01-03) rejects
# 1.1.0 manifests outright, so 1.0.0 is the default and hooks travel in hooks/hooks.json.
# Set to '1.1.0' and rerun with --write to ship portable hooks in a root hooks.json.
SPEC_VERSION = '1.0.0'
SPEC = f'https://agent-plugins.org/schemas/{SPEC_VERSION}/'

CONTEXT = (
    'wkm-agent-skills is installed. For any software task (build, change, fix, refactor, optimize, review, '
    'release, or explain a codebase), load the skill-orchestrator skill once per task and follow it without '
    'asking the user which skill to use. Skip it for non-coding chat. Reply in the user\'s language. '
    'Always: no secrets in code or logs; no irreversible change to real data without a backup; never report '
    'a check you did not run.'
)


def js(o):
    return json.dumps(o, indent=2, ensure_ascii=False) + '\n'


base = {'name': NAME, 'version': VERSION, 'description': DESC, 'author': AUTHOR,
        'homepage': REPO, 'repository': REPO, 'license': 'MIT', 'keywords': KEYS}

INTERFACE = {
    'displayName': 'WKM Agent Skills', 'shortDescription': 'Engineering workflows that pick themselves',
    'longDescription': DESC, 'developerName': 'wisdom-km', 'category': 'Developer Tools',
    'capabilities': ['Interactive', 'Read', 'Write'], 'websiteURL': REPO,
    'defaultPrompt': ['Help me build an app from this idea.', 'Find out why this is broken and fix it.']}


def native_hooks(var):
    return js({'hooks': {'SessionStart': [{'matcher': 'startup|resume|clear|compact', 'hooks': [
        {'type': 'command', 'command': '"${' + var + '}/hooks/session-start.cmd" native'}]}]}})


portable = SPEC_VERSION != '1.0.0'
manifest = {'$schema': SPEC + 'plugin.schema.json', **base}
if not portable:
    manifest['extensions'] = {'com.openai': {'hooks': './hooks/hooks-codex.json', 'interface': INTERFACE}}

files = {
    'plugin.json': js(manifest),
    '.claude-plugin/plugin.json': js(base),
    '.claude-plugin/marketplace.json': js({'name': MARKET, 'owner': AUTHOR, 'description': DESC, 'plugins': [
        {'name': NAME, 'source': './', 'version': VERSION, 'description': DESC, 'category': 'development'}]}),
    '.codex-plugin/plugin.json': js({**base, 'skills': './skills/', 'hooks': './hooks/hooks-codex.json',
                                     'interface': INTERFACE}),
    '.agents/plugins/marketplace.json': js({'name': MARKET, 'interface': {'displayName': 'wisdom-km'}, 'plugins': [
        {'name': NAME, 'source': {'source': 'local', 'path': './'},
         'policy': {'installation': 'AVAILABLE', 'authentication': 'ON_INSTALL'}, 'category': 'Developer Tools'}]}),
    'hooks/hooks.json': native_hooks('CLAUDE_PLUGIN_ROOT'),
    'hooks/hooks-codex.json': native_hooks('PLUGIN_ROOT'),
    'hooks/context-native.json': json.dumps({'hookSpecificOutput': {
        'hookEventName': 'SessionStart', 'additionalContext': CONTEXT}}) + '\n',
}
if portable:
    files['hooks.json'] = js({'$schema': SPEC + 'hooks.schema.json', 'hooks': {
        'SessionStart': [{'command': './hooks/session-start.cmd', 'args': ['portable']}]}})
    files['hooks/context-portable.json'] = json.dumps({'additional_context': CONTEXT}) + '\n'
else:
    for old in ('hooks.json', 'hooks/context-portable.json'):
        if (ROOT / old).exists():
            if sys.argv[1:] == ['--write']:
                (ROOT / old).unlink()
            else:
                sys.exit(f'Unexpected {old}')

stale = []
for name, body in files.items():
    p = ROOT / name
    if sys.argv[1:] == ['--write']:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(body.encode())
    elif not p.exists() or p.read_text(encoding='utf8') != body:
        stale.append(name)
if stale:
    sys.exit('Stale: ' + ', '.join(stale) + '. Run python3 scripts/build.py --write')
print(len(files), 'generated files')
