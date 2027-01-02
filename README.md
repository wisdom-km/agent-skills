# WKM Agent Skills

English | [简体中文](README.zh-CN.md)

General-purpose engineering skills for coding agents. Install once, then just describe what you want. The agent picks the workflow, scales the process to the risk, checks the result in the running product, and tells you what was and was not verified.

Works with Claude Code, Codex, Grok Build, and other agents that support Agent Skills.

## How it works

![How WKM Agent Skills works: you ask in plain words; the agent understands the request, judges the risk, picks an approach, builds in small steps, verifies and reviews the result, and reports honestly. Three red lines apply at every step.](docs/assets/how-it-works.svg)

The three [red lines](skills/project-essentials/MANDATORY.md) apply at every step: no leaked secrets, no irreversible change to real data without a backup, and no invented results. The diagram shows the typical path for building and fixing; for questions, discussion, or a review on its own, the agent stays read-only. If it does not start on its own in your setup, see [Automatic start](#automatic-start).

## Install

**Claude Code**

```sh
/plugin install wkm-agent-skills --marketplace wisdom-km/agent-skills
```

**Codex**

```sh
codex plugin marketplace add wisdom-km/agent-skills
codex plugin add wkm-agent-skills@wisdom-km
```

**Grok Build**

```sh
grok plugin install wisdom-km/agent-skills --trust
```

**GitHub Copilot CLI**

```sh
copilot plugin marketplace add wisdom-km/agent-skills
copilot plugin install wkm-agent-skills@wisdom-km
```

**Antigravity**

```sh
agy plugin install https://github.com/wisdom-km/agent-skills
```

**Any other agent**

```sh
npx skills add wisdom-km/agent-skills
```

Install every skill so routing has everything available. Use one install method per agent to avoid duplicates.

### Automatic start

The plugin includes a session-start hook that prints one short reminder to use `skill-orchestrator`. It needs no runtime, reads no project files, and sends nothing anywhere. Codex runs plugin hooks only after you trust them in `/hooks`. Set `WKM_SKILLS_NO_HOOK=1` to silence it.

If your install has no hooks and the agent ignores the skills, add this line to your user-level instructions:

```text
For any software task, load the `skill-orchestrator` skill first and follow it.
```

## Use

Talk normally, in any language. The skills are written in English; the agent replies in yours.

- "I want an app to track inventory for my shop."
- "Checkout fails intermittently since Tuesday. Fix it."
- "The installer is 300 MB. Make it smaller."

You never choose a skill. The agent also adapts to you: brief and direct when you write like an engineer, more guidance and plain language when you don't. Say "keep it brief" or "walk me through it" at any time.

## What's inside

| Skill | Layer | Purpose |
| --- | --- | --- |
| [`skill-orchestrator`](skills/skill-orchestrator/SKILL.md) | Entry | Any software task. Routes to the right workflow and skills. |
| [`architecture-from-idea`](skills/architecture-from-idea/SKILL.md) | Core | New project or major subsystem: choose tier, stack, and structure. |
| [`agent-constraint-docs`](skills/agent-constraint-docs/SKILL.md) | Core | Write or trim AGENTS.md, specs, rules, and decision records for agents. |
| [`vibe-coding-loop`](skills/vibe-coding-loop/SKILL.md) | Core | Implement a feature or change from plan to verified commit. |
| [`project-essentials`](skills/project-essentials/SKILL.md) | Core | Check engineering basics, gates, waivers, and release readiness. |
| [`architecture-guardrails`](skills/architecture-guardrails/SKILL.md) | Core | Turn rules into automated enforcement: types, lint, CI, hooks, budgets. |
| [`debug-with-logs`](skills/debug-with-logs/SKILL.md) | Core | Diagnose a failure with an unknown cause; design logging. |
| [`runtime-verification`](skills/runtime-verification/SKILL.md) | Core | Create or run a project-specific way to drive the real app and capture proof. |
| [`independent-code-review`](skills/independent-code-review/SKILL.md) | Core | Review a diff or PR for correctness, safety, and design. |
| [`optimize-speed-and-size`](skills/optimize-speed-and-size/SKILL.md) | Core | Reduce latency, memory, build size, or export size with measurements. |
| [`llm-chat-harness`](skills/llm-chat-harness/SKILL.md) | Specialist | Build features powered by a language model. |
| [`ai-action-safety`](skills/ai-action-safety/SKILL.md) | Specialist | Let model output change state safely. |
| [`real-model-evaluation`](skills/real-model-evaluation/SKILL.md) | Specialist | Measure behavior of a live model. |
| [`always-on-agents`](skills/always-on-agents/SKILL.md) | Specialist | Agents that run unattended on schedules or events. |
| [`data-recovery-drill`](skills/data-recovery-drill/SKILL.md) | Specialist | Prove data survives corruption, interruption, or migration. |
| [`stitch-ui`](skills/stitch-ui/SKILL.md) | Specialist | Only with a Google Stitch design or on request. Setup: [mcp-setup.md](skills/stitch-ui/mcp-setup.md). |

Playbooks cover taking over code, refactoring and migration, API and data design, UI quality, parallel work, and releases, backed by a pitfalls index and platform notes. See [NAVIGATION.md](NAVIGATION.md).

## How it behaves

- **Process follows risk.** A copy fix gets one check and one line. A schema migration gets the full gate and an independent review.
- **Few questions.** The agent proposes first and asks only about what changes the outcome. It always asks before spending money, publishing, or doing something irreversible.
- **Three red lines:** no leaked secrets, no irreversible change to real data without a backup, no invented results. Details in [MANDATORY.md](skills/project-essentials/MANDATORY.md).
- **Nothing is added to your repo by default.** Teams that want a pinned copy can use [project sync](skills/skill-orchestrator/references/sync.md).

## Limits

Skills improve consistency; they cannot guarantee expert results from every model. Host support for hooks and subagents varies, and [fallbacks](skills/skill-orchestrator/references/hosts.md) apply. `stitch-ui` is kept unchanged and is written mostly in Chinese.

## Maintain

See [AGENTS.md](AGENTS.md), the [authoring guide](docs/authoring.md), [evals](evals/README.md), and [sources](docs/sources.md). MIT licensed.
