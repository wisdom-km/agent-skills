---
name: project-essentials
description: "Use to check a project against required engineering basics or to prepare a release: pre-release checklist, gate report, waivers, secrets, backups, dependency pinning, security basics."
---
# Project essentials

> Gates and red lines: [MANDATORY.md](MANDATORY.md). Reply in the user's language; write project docs in the project's language.

## When

Starting a project, auditing an inherited one, preparing a release, or when someone asks what is required. For an ordinary coding task, the project's own check command is enough.

## Outcome

The project has the basics its tier and risk call for, and every claim about them is backed by evidence.

## How

1. Establish tier and conditions ([D], [P-dist], [P-net]) from the code and the request. State assumptions.
2. Pick the gate (G0-G3). Read only the essentials files for items in play.
3. Run what can be run. Prefer `scripts/check` or the project's equivalent over manual inspection.
4. Report gaps with the smallest fix for each, and offer to do them.

### Starting (G0)

Set up the cheap foundations before business code: git, ignored `.env`, one run command, pinned dependencies. Record tier and conditions in `AGENTS.md`.

### Inheriting a project

Survey once and list gaps by risk. Do not hold unrelated work hostage to old gaps, and do not retrofit everything at once. Fix what the current change touches; schedule the rest.

### Releasing (G3)

Follow [essentials/release.md](essentials/release.md). Pre-release checks authorize publishing; post-release checks confirm the tag and the distributed artifact. Publishing itself needs the user's go-ahead.

### When a drill is needed

If losing data would hurt and restore has never been proven, or the storage format changed, use `data-recovery-drill`.

## Reference

| Topic | ID | File |
| --- | --- | --- |
| Version control | M-01 | [version-control](essentials/version-control.md) |
| Run and README | M-02 | [run-and-readme](essentials/run-and-readme.md) |
| Config and secrets | M-03 | [config-and-secrets](essentials/config-and-secrets.md) |
| Errors | M-05 | [errors](essentials/errors.md) |
| Tests | M-06 | [tests](essentials/tests.md) |
| Dependencies | M-09 | [dependencies](essentials/dependencies.md) |
| Security basics | M-10 | [security-basics](essentials/security-basics.md) |
| Data safety | M-11 | [data-safety](essentials/data-safety.md) |
| Release | M-13 | [release](essentials/release.md) |
| After launch | M-14 | [after-launch](essentials/after-launch.md) |

Logging (M-04) lives in `debug-with-logs`; docs (M-12) in `agent-constraint-docs`.

## Stop and ask

- A secret may have leaked.
- The next step deletes or rewrites real data, spends money, or publishes.
- The user wants to skip a MUST. Explain the risk in one sentence, then record a waiver if they confirm.

## Reporting

For a non-technical reader, drop the IDs and say what is protected and what is exposed. For an engineer, IDs and commands are fine. The underlying record is the same.

## Done when

Every MUST in scope is PASS, WAIVED, or justified N/A, or the report names each unmet item and its fix.

## Pitfalls

- Treating a prototype that holds real data as exempt. [D] and [P] apply at every tier.
- Producing a long table of copied rows instead of running the check.
- Adding heavyweight process to a demo. Each demo item should take minutes.
