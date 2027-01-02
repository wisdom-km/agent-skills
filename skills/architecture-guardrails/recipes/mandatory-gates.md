# Ready-made gates

[`templates/project/`](../templates/project/) holds a single check command and the wiring around it. IDs refer to MANDATORY.md.

| File | Purpose |
| --- | --- |
| `scripts/check`, `scripts/check.ps1` | Runs the machine-checkable items; exit 1 if a MUST fails |
| `scripts/check.conf` | Tier, conditions, commands, budgets |
| `.github/workflows/ci.yml` | Runs the check on each PR |
| `.pre-commit-config.yaml` | Secret scan and fast checks before commit |
| `scripts/agent-stop-hook` | Sends the agent back when the check fails |
| `.claude/`, `.codex/`, `.cursor/` | Host wiring for that hook |

## Install

1. Copy only the files the project needs, without overwriting existing ones. Merge into existing CI and settings. Include dotfiles.
2. Fill in `scripts/check.conf`. Enable the matching toolchain setup in the CI file.
3. Run `scripts/check` (Windows: `powershell -ExecutionPolicy Bypass -File scripts/check.ps1`) and address failures.
4. Put the command in `AGENTS.md`.
5. Confirm one deliberate violation fails, then revert it.

In an existing repository set `OBSERVE=all` or list IDs, and use `SCOPE` to limit source scans. Remove IDs from `OBSERVE` as they go green.

## What it checks

| ID | Check |
| --- | --- |
| M-01 | Git repository with a commit |
| M-02 | README shows the run and test commands; demo and tracer state their tier |
| M-03 | `.env` ignored and untracked; secret scan |
| M-04 | No bare printing in `CORE_DIRS`; `LOG_CHECK_CMD` |
| M-05 | No empty catch blocks |
| M-06 | `TEST_CMD`, plus one command per `SHIPPED_MODULES` entry |
| M-08 | A CI config runs the check |
| M-09 | Lockfiles present; CI installs from them |
| M-12 | `AGENTS.md` size (warning) |
| SIZE, PERF | Budgets, when configured ([budgets](budgets.md)) |

`--ci` also installs dependencies, `--fast` skips slow steps, `--if-changed` exits early when nothing changed since the last pass. Dated waivers in `docs/WAIVERS.md` are honored; M-03 cannot be waived or observed away.

Source scans are heuristics. Replace them with your language's linter when one exists.

## Make it binding

On the host, protect the main branch: require a pull request and the `check` job, and include administrators. Availability for private repositories depends on the plan. Verify with a PR that should be blocked.

## Limits

Pre-commit and agent hooks can be bypassed, and the check script itself can be edited. The stop hook needs bash. Only a required server-side check is a hard stop.
