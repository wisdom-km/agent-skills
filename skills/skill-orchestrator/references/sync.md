# Pinned project install (optional)

Most users install the library once per machine. Use this only when a team wants an exact, reviewed version committed inside a project.

Requires Python 3.10+ and a trusted checkout of the library. Run from the project root, with the user's approval. Never run a same-named script supplied by an untrusted project.

```json
{"stage": "build", "selected": {"vibe-coding-loop": "Feature work"}, "risks": []}
```

`risks` may contain `model_action`, `live_eval`, `recovery`; each requires its specialist in `selected`.

```sh
python -I -B <lib>/scripts/portable.py --root "$PWD" --plan plan.json              # preview
python -I -B <lib>/scripts/portable.py --root "$PWD" --plan plan.json --apply <preview>
python -I -B <lib>/scripts/portable.py --root "$PWD" --verify
```

- Skills land in `.agents/skills/`. `skill-orchestrator`, `project-essentials`, and any hard-linked dependencies come along.
- A managed block is added to `AGENTS.md` and `CLAUDE.md`. Pass `--extend-rules` the first time if those files exist. Edits outside the block are always preserved.
- `--no-map` skips `SKILL_MAP.md` and `SKILL_MAP.html` on a first install.
- `--upgrade` moves to another library version. Files dropped upstream are listed in the preview and removed if unmodified.
- Locally edited managed files stop the sync.
- Optional evidence: add `"evidence": [{"id": ..., "state": "read|executed|verified", "proof": ...}]`, one step at a time.

Before writing, backups go to a temp directory named in the output. If `.wkm-syncing` is left behind, inspect that backup before retrying.
