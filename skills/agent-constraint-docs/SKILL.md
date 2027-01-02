---
name: agent-constraint-docs
description: "Use to write, restructure, or trim AGENTS.md, CLAUDE.md, specs, architecture notes, decision records, or plans, so coding agents get short, accurate project context."
---
# Project docs for agents

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Write for the next agent session, which remembers nothing. Every line costs attention on every task.

## Principles

- Write what cannot be discovered quickly from the code: commands, reasons, boundaries, traps.
- Make rules checkable. Give a command, path, or number instead of "keep it clean".
- One home per fact; link from elsewhere.
- Mark what is unverified or not yet measured.
- Keep history out of instructions. Changelogs, incident stories, and evidence live elsewhere.
- Generate docs for this project from its own facts. Never paste this library's text into it.

## How much

| Tier | Write |
| --- | --- |
| demo | README with run command. At most a few lines in `AGENTS.md`. |
| tracer | Short `AGENTS.md`, a decision log, allowed dependencies. |
| long | Add architecture, rules, and decision records as they are needed. Split long files by topic. |

Create a document when there is something to put in it. Empty templates are clutter.

## AGENTS.md

Aim for under 100 lines. Template: [templates/AGENTS.md](templates/AGENTS.md).

1. What the product is, in a sentence.
2. Commands: install, run, single test, full check, logs.
3. Mandatory items: tier, conditions, the full check, where waivers live, and that unmet MUSTs block "done".
4. Where to look for each kind of task (a routing table). If screens come from Stitch, add a row pointing to `stitch-ui`.
5. The few rules that are specific to this project, each with its reason.
6. Traps: things that look unused but are not, generated files, legacy patterns not to copy.
7. When to stop and ask.

Other hosts: `CLAUDE.md` can contain `@AGENTS.md`. Add host-specific pointer files only for hosts in use. Put area-specific guidance in nested `AGENTS.md` files. Some hosts cap the total size, so stay well below 32 KiB.

## Other documents

| Need | Template |
| --- | --- |
| Product scope and acceptance criteria | [PRD](templates/PRD.md) |
| Structure, boundaries, data, budgets | [ARCHITECTURE](templates/ARCHITECTURE.md) |
| Engineering rules and how each is enforced | [RULES](templates/RULES.md) |
| One significant decision | [ADR](templates/ADR.md) |
| Multi-session work | [EXEC-PLAN](templates/EXEC-PLAN.md) |
| Task brief | [TASK_ISSUE](templates/TASK_ISSUE.md) |
| Pull request | [PR_TEMPLATE](templates/PR_TEMPLATE.md) |
| Acceptance evidence | [ACCEPTANCE](templates/ACCEPTANCE.md) |
| Incident review | [INCIDENT](templates/INCIDENT.md) |
| Optional record of skills used | [SKILL_MAP](templates/SKILL_MAP.md) |

## Trimming existing docs

1. Check each claim against the repository. Fix or delete what is wrong.
2. Remove generic advice, descriptions of what the code plainly shows, and history.
3. Collapse duplicates into one home.
4. Move long, rarely needed material out and link it.
5. Propose turning repeatedly ignored rules into checks (`architecture-guardrails`).

Preserve decisions and the reasons behind them. Show the user what meaning was removed, if any.

## When a requirement changes

Update every place that states it in the same change: spec, plan, tests, and acceptance examples. Note who decided. Add a check that the dropped behavior is gone. If two sources conflict and the owner is unclear, ask.

## Done when

A fresh session can find the commands, the rules for its task, and where to look next from `AGENTS.md` alone, and every command in it has been run.

## Pitfalls

- Appending a rule after every incident until nothing is read.
- Describing the intended architecture as if it were the current one.
- Copying the same instruction into several host files that then drift.
