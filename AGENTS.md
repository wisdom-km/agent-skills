# AGENTS.md

This repository is a library of agent skills. These rules are for maintaining it.

- Read [docs/authoring.md](docs/authoring.md) before editing a skill.
- `skills/stitch-ui/` is frozen. Do not modify any byte in it, and keep the paths and IDs it references valid.
- Gate rules live only in [MANDATORY.md](skills/project-essentials/MANDATORY.md).
- Content is English. Exceptions: `README.zh-CN.md`, `docs/assets/how-it-works.zh-CN.svg`, verbatim quotes in `docs/approvals.md`, eval prompts, legacy compatibility strings, and `stitch-ui`.
- After changes run:

```sh
python3 scripts/build.py --write && python3 scripts/catalog.py --write
git add -A && python3 scripts/bundle.py --write
python3 scripts/validate.py && python3 -m unittest discover -s evals -p 'test_*.py'
```

- Record owner approvals in [docs/approvals.md](docs/approvals.md). Never record usage from consumer projects here.
