# Authoring guide

## Principles

- Fix outcomes, boundaries, and evidence. Offer steps as defaults.
- Every rule should say when it applies and, if not obvious, why.
- Write for an agent. No tutorials in `SKILL.md`.
- General lessons only. Strip project names and business details.
- One home per rule. Elsewhere, point to it.
- Describe capabilities, not host-specific tool names.
- Absorb ideas from outside sources in original words and credit them in [sources.md](sources.md).

## Shape of a skill

```
---
name: folder-name
description: "Use when ... (what it does, in the words a user would say)"
---
# Title

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.
```

Then, as fits: when to use, outcome, decisions or default steps, done when, pitfalls.

Limits enforced by `scripts/validate.py` (see `scripts/policy.json`): description about 200 characters, `SKILL.md` under 160 lines and 10 KB.

## Adding content

Prefer, in order: sharpen an existing rule, add a pitfall entry, add a reference file, add a playbook, add a skill. Add a skill only for work a user would request on its own. Remove rules that evals show bring no benefit.

For a new skill, add a row to `NAVIGATION.md` and a case to `evals/routing.json`.

When the overall workflow in `skill-orchestrator` changes, update both overview diagrams in `docs/assets/` (`how-it-works.svg` and `how-it-works.zh-CN.svg`).

## Glossary

| Term | Meaning |
| --- | --- |
| demo / tracer / long | Project tiers (prototype, tracer bullet, long-lived) |
| low / standard / high | Risk of a single change |
| gate report | Evidence table for G0-G3 |
| red lines | R-1 to R-3 |
| common excuses, red flags | Now folded into "Pitfalls" and stop conditions |
| Is the architecture intact? | Third review question |
