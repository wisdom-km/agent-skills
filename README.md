# agent-skills

Describe the outcome you want. With the [portable startup workflow](docs/portable-start.md), the assistant resolves uncertainty over multiple turns and waits for scope and start approval. Existing manual use remains available.

**English** | [Chinese](README.zh-CN.md)

Agent skills for building software with an AI coding assistant. You bring an idea. The assistant picks how strict the project should be, writes the architecture down, then changes code under those rules. If a required item fails, it may not say "done".

Each skill is a folder with a `SKILL.md` file in the [Agent Skills](https://agentskills.io) format. It works with assistants that read that format, including [Cursor](https://cursor.com/docs/skills), [Claude Code](https://code.claude.com/docs/en/skills), and [Codex](https://learn.chatgpt.com/docs/build-skills).

The assistant chooses a skill from its `description`. That field is in English and includes Chinese trigger phrases. The steps, templates, and helper files are in Simplified Chinese.

Think of it as the co-pilot's checklist. The assistant still flies the plane. At fixed moments it ticks every item.

## Contents

- [Start where you are](#start-where-you-are)
- [How they fit together](#how-they-fit-together)
- [The thirteen skills](#the-thirteen-skills)
- [Connect Stitch MCP](#connect-stitch-mcp)
- [Tiers, gates, and red lines](#tiers-gates-and-red-lines)
- [Five habits at the door](#five-habits-at-the-door)
- [Install](#install)
- [Logs and machine checks](#logs-and-machine-checks)
- [Repository layout](#repository-layout)
- [Contributing](#contributing)

## Start where you are

Use the entries below as examples. You can describe your goal in your own words.

| You are here | Open | You can say |
| --- | --- | --- |
| You have an idea and no architecture yet | [`architecture-from-idea`](skills/architecture-from-idea/) | I have not chosen an architecture, and I do not know how to split the layers. Choose prototype, tracer bullet, or long-lived, and write the decisions down. Do not write feature code yet. |
| Architecture is agreed and not written down yet | [`agent-constraint-docs`](skills/agent-constraint-docs/) | Architecture is agreed. The next step is the docs. Generate the documents the assistant will follow. |
| Docs exist and you have one coding task | [`vibe-coding-loop`](skills/vibe-coding-loop/) | The docs are in place. This round does only this: … (describe the feature). When you finish, give me the G1 gate table. |
| You are about to merge | [`vibe-coding-loop`](skills/vibe-coding-loop/) | Ready to merge? Three reviewers, one sentence each, with evidence. If any sentence is missing, do not say it can merge. |
| A rule must hold with no exceptions | [`architecture-guardrails`](skills/architecture-guardrails/) | The next step is a gate. Turn this rule into CI. Do not leave it as prose. |
| Something is broken and you do not know why | [`debug-with-logs`](skills/debug-with-logs/) | It worked yesterday and the screen is blank today. Do not change code yet. Use the logs and tell me which layer broke. |
| A new project, a takeover, or a release | [`project-essentials`](skills/project-essentials/) | This is a new project. Before release, check which items are mandatory. Do the smallest version of each. |
| An assistant that should work while you are away | [`always-on-agents`](skills/always-on-agents/) | Build an always-on agent that messages me every morning. First ask whether it really needs to be always-on, then design the five parts. No feature code yet. |
| An in-app assistant the user talks to | [`llm-chat-harness`](skills/llm-chat-harness/) | Add an in-app assistant. Replies are slow or cut off. Design the local fast path before calling a model. |
| Guard model-proposed mutations, target binding, confirmation and replay | [`ai-action-safety`](skills/ai-action-safety/) | Review a tool that edits the last submitted work order. |
| Evaluate live model behavior with held-out tasks, service controls and independent outcome checks | [`real-model-evaluation`](skills/real-model-evaluation/) | Compare two providers on a held-out set of support requests. |
| Rehearse interrupted restore, corruption and storage exhaustion on disposable copies | [`data-recovery-drill`](skills/data-recovery-drill/) | Test rollback on a disposable copy with an isolated storage limit. |
| A screen designed in Google Stitch | [`stitch-ui`](skills/stitch-ui/) | On the web, copy `code.html` as-is. For a native app, translate `DESIGN.md` into theme tokens. No WebView. Save screenshots at 1440×900 and 390×844 for the web path. |

## How they fit together

A solid arrow is the usual next step. A dashed arrow is conditional, and you can take it again later.

```mermaid
flowchart LR
  A["architecture-from-idea"] --> B["agent-constraint-docs"]
  B --> C["vibe-coding-loop"]
  A -.-> F["project-essentials"]
  A -.-> G["always-on-agents"]
  A -.-> I["llm-chat-harness"]
  I -.-> J["ai-action-safety"]
  I -.-> K["real-model-evaluation"]
  C -.-> K
  F -.-> L["data-recovery-drill"]
  B -.-> D["architecture-guardrails"]
  C -.-> D
  C -.-> E["debug-with-logs"]
  E -.-> C
  G -.-> B
  I -.-> B
  C -.-> H["stitch-ui"]
  C -.-> I
```

If the picture is hard to read:

1. No architecture yet: `architecture-from-idea` chooses the tier. Once it is agreed, `agent-constraint-docs` writes the documents the assistant will follow.
2. After the docs exist, use `vibe-coding-loop` once per coding task. One chat for a whole app leaves half-finished work.
3. `project-essentials` runs alongside the path. It is the checklist at the start and at release.
4. Use `architecture-guardrails` when a rule cannot have exceptions. At any stage, if something is broken and the cause is unknown, use `debug-with-logs` first, then come back to the coding loop.
5. Use `always-on-agents` only for an assistant that wakes on events or timers. Use `llm-chat-harness` only for an in-app assistant the user talks to face to face. Use `stitch-ui` when the screen comes from Google Stitch: copy `code.html` on the web, and translate `DESIGN.md` for a native app with no WebView.

The picture and the source of each arrow are in [`NAVIGATION.md`](NAVIGATION.md). This repository stores that catalog only. A project's own history lives in `SKILL_MAP.md` and `SKILL_MAP.html` at that project's root. Blank copies are [`SKILL_MAP.md`](skills/agent-constraint-docs/templates/SKILL_MAP.md) and [`SKILL_MAP.html`](skills/agent-constraint-docs/templates/SKILL_MAP.html). Two projects can share one skills directory and still keep separate histories.

Reading a skill, or installing it, is not the same as having used it. Opening the HTML page does not update those two files. The paragraph to paste the first time you start a project is in [`NAVIGATION.md`](NAVIGATION.md).

## The thirteen skills

| Skill | What it does | What you get |
| --- | --- | --- |
| [`skill-orchestrator`](skills/skill-orchestrator/) | Clarify scope and coordinate capabilities | Explicit decisions, scoped versions and evidence |
| [`architecture-from-idea`](skills/architecture-from-idea/) | You have an idea or a new project. Choose a path before any feature code | A tier, layers and a dependency rule, and one ADR per key decision. If the product has a screen, the ADR records where the visual source lives |
| [`agent-constraint-docs`](skills/agent-constraint-docs/) | Architecture is agreed, or being agreed, and the next step is the docs the assistant will follow | `AGENTS.md`, PRD, ARCHITECTURE, RULES, plus plan, ADR, PR, and task templates. `AGENTS.md` stays a short index, about 100 lines |
| [`vibe-coding-loop`](skills/vibe-coding-loop/) | Docs exist. One round per coding task | A scoped task, a plan when the task is not small, the change, real command evidence, a review, and a gate table |
| [`architecture-guardrails`](skills/architecture-guardrails/) | A rule must hold with no exceptions, as a linter, structural test, CI check, or hook | A check whose failure message says how to fix it, plus gate files you can copy into the project |
| [`debug-with-logs`](skills/debug-with-logs/) | An error, a crash, a blank screen, a failing test, or "it worked yesterday", and the cause is still unknown | Repro steps, a root cause read from the logs by `request_id`, a minimal fix, one regression test, and a bug report you can hand to the assistant |
| [`project-essentials`](skills/project-essentials/) | You start a project, pick one up, or prepare to share or release it | [`MANDATORY.md`](skills/project-essentials/MANDATORY.md), the checklist shared by every skill, and the software basics for the chosen tier |
| [`always-on-agents`](skills/always-on-agents/) | You want an assistant that wakes on events or timers and works while you are away | A check of whether you really need that, then a design for five parts: inbox, timers, memory, permissions, and outbox. This step writes no feature code. The assistant sleeps most of the time and wakes for one run. The SQL and the checks are this repo's own, and have not been validated at scale |
| [`llm-chat-harness`](skills/llm-chat-harness/) | You want an assistant inside the app, talking with the user face to face | A local fast path, facts computed in code, streaming that reads `finish_reason` first, a client layout engine, and chat state that keeps drafts. Background agents stay in `always-on-agents` |
| [`ai-action-safety`](skills/ai-action-safety/) | Guard model-proposed mutations, target binding, confirmation and replay | Review a tool that edits the last submitted work order. |
| [`real-model-evaluation`](skills/real-model-evaluation/) | Evaluate live model behavior with held-out tasks, service controls and independent outcome checks | Compare two providers on a held-out set of support requests. |
| [`data-recovery-drill`](skills/data-recovery-drill/) | Rehearse interrupted restore, corruption and storage exhaustion on disposable copies | Test rollback on a disposable copy with an isolated storage limit. |
| [`stitch-ui`](skills/stitch-ui/) | A screen was designed in Google Stitch, or the built screen has drifted from that design | On the web, HTML structure and Tailwind class names copied as-is from `code.html`, Tailwind compiled locally, and screenshots at two viewports. On a native app, `DESIGN.md` and `preview.png` become theme tokens and shared components, with no WebView and no runtime CDN. Client setup is [`mcp-setup.md`](skills/stitch-ui/mcp-setup.md) |

Install the **whole folder**. The files beside `SKILL.md` are opened only when a step needs them. Copying `SKILL.md` alone drops the templates.

| Skill | Copy these too |
| --- | --- |
| `architecture-from-idea` | `DEMO.md` (prototype), `LONG.md` (long-lived), `PRINCIPLES.md` (plain-language terms), `LOGGING.md` (log fields) |
| `agent-constraint-docs` | Blank files in `templates/`, including the usage-map templates `SKILL_MAP.md` and `SKILL_MAP.html` |
| `vibe-coding-loop` | `SKILL.md` only |
| `architecture-guardrails` | `recipes/` (dependency direction, file size, hooks, logging, mandatory gates); `templates/project/` (copy into your project) |
| `debug-with-logs` | `WORKFLOW.md` (the locating steps), `LOGS.md` (what a useful log looks like, and where logs live on each platform), `BUG_REPORT.md` |
| `project-essentials` | `MANDATORY.md`; one short file per essential in `essentials/`; `.env.example`, `CHANGELOG.md`, `GATE_REPORT.md`, and `WAIVERS.md` in `templates/` |
| `always-on-agents` | `PRINCIPLES.md`, `CHECKLIST.md`; `inbox.sql`, `timers.sql`, `outbox.sql`, `MEMORY.md`, `PERMISSIONS.md`, and `SEND_POLICY.md` in `templates/` |
| `llm-chat-harness` | `SKILL.md`; `references/prompt-blueprint.md` (static system prompt and dynamic XML user skeleton) |
| `ai-action-safety` | `SKILL.md` · [references](skills/ai-action-safety/references/) · [templates](skills/ai-action-safety/templates/) |
| `real-model-evaluation` | `SKILL.md` · [references](skills/real-model-evaluation/references/) · [templates](skills/real-model-evaluation/templates/) |
| `data-recovery-drill` | `SKILL.md` · [references](skills/data-recovery-drill/references/) · [templates](skills/data-recovery-drill/templates/) |
| `stitch-ui` | `SKILL.md` (steps), `README.md` (short note), `mcp-setup.md` and `mcp-setup.zh-CN.md` (how to connect Stitch MCP) |

## Connect Stitch MCP

Google Stitch MCP is one remote server at `https://stitch.googleapis.com/mcp`. The client sends the header `X-Goog-Api-Key`. Create the key in Stitch under Settings, then API Keys. Keep it in `STITCH_API_KEY` or in that client's local config.

Cursor, Codex, Claude Code, Grok Build, Antigravity, and Gemini CLI each have a config block in [`skills/stitch-ui/mcp-setup.md`](skills/stitch-ui/mcp-setup.md). The Chinese copy is [`mcp-setup.zh-CN.md`](skills/stitch-ui/mcp-setup.zh-CN.md). After the server is connected, [`stitch-ui`](skills/stitch-ui/SKILL.md) step 0 is how the assistant saves `code.html`.

## Tiers, gates, and red lines

Everyday version: a pre-flight checklist. The full list is only [`MANDATORY.md`](skills/project-essentials/MANDATORY.md), items M-01 to M-15. This section is the short form.

Each item is **MUST** (stop if it fails), **SHOULD** (write it in the table; you may continue if it fails), or **—** (not used at this tier).

### Three tiers

Chosen in `architecture-from-idea`.

| Tier | In one sentence | MUST items that always apply |
| --- | --- | --- |
| Prototype | Answers one question, then is thrown away. The first line of the README says it will be thrown away | 7: version control (M-01), one command to run plus a README (M-02), no secrets in the repo (M-03), minimal logs (M-04), no swallowed errors (M-05), the assistant explains the change in plain words before commit (M-07), committed lockfile (M-09) |
| Tracer bullet | The thinnest real path through the whole system, kept as the skeleton | 10: a stronger M-01 through M-09, plus decision and architecture notes (M-12) |
| Long-lived | Will evolve, ship, and be changed by several people or assistants | 11: everything in the tracer bullet, plus a version number, CHANGELOG, and rollback steps (M-13) |

Two conditions depend on the project:

- It stores real user data (marked [D]): every tier also does data safety (M-11).
- Other people can reach it (marked [P]): every tier also does the 8 beginner security basics (M-10). A long-lived project also adds health checks and error reporting (M-14).

A smoke test on a prototype is recommended. If tests already exist and they fail, the prototype is blocked too.

If the tier is unknown, ask. If nobody can answer, run as a tracer bullet and say so on the first row of the gate table.

An architecture built so the system can keep changing is a poor fit for a throwaway prototype. A throwaway approach is a poor fit for a system that must keep evolving.

### Four gates

| Gate | When | If it fails |
| --- | --- | --- |
| G0 start | After the tier is chosen, before the first line of feature code. Also when you pick up an existing project | Fill the required items first |
| G1 done | Before calling a task done. Also after each bug fix | Do not call it done |
| G2 merge | Before merging into the main branch | Do not merge. Three reviewers, one sentence each, with evidence |
| G3 release | Before the first time other people use it, and before every release | Do not release |

Projects with no pull request, committing straight to the main branch (most prototypes): check the G2 items together with G1 before each commit.

Each cell is only **PASS**, **FAIL**, **WAIVED**, or **N/A**. A PASS needs evidence: the command and its exit code, the full commit id, the environment, a file path, or a log line. No evidence means FAIL. If a permission or the network blocked the check, that is also FAIL, and the evidence says what blocked it. The blank table is [`GATE_REPORT.md`](skills/project-essentials/templates/GATE_REPORT.md).

A waiver counts only when you say so in your own words, recorded in the project's `docs/WAIVERS.md`. The assistant cannot waive an item by itself. A long-lived project also writes an ADR for each waiver.

### Three red lines

They apply at every tier. Nothing anyone says can waive them. The full text is in `MANDATORY.md`.

1. **R-1** Secrets do not enter the repo, and they do not enter logs.
2. **R-2** No irreversible change to real user data (delete, overwrite, or change structure) without a backup.
3. **R-3** Do not invent test results or check results, including evidence in the gate table.

## Five habits at the door

These five habits are borrowed from how [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) is used, and written into these thirteen skills. That pack's 26 skills are not copied here. How to use and update them: [`docs/five-checks.md`](docs/five-checks.md).

| Habit | Where | What it does |
| --- | --- | --- |
| Excuse table | Top of every `SKILL.md` | The left column is the excuse the assistant likes to give. The right column is the required action |
| Stop lines | Next to the excuse table, always five rows | See it, stop. The first three rows are the red lines above |
| Light pocket | `SKILL.md` keeps the steps and the evidence of done | Longer explanations live in the files beside it, opened when a step needs them |
| Routing quiz | [`evals/routing.json`](evals/routing.json) | Thirteen sentences a person might say. Each sentence matches one skill. After you change a trigger, run `pwsh scripts/check-routing.ps1` from the repo root |
| Three reviewers | `vibe-coding-loop`, step 6 | Before merge, one sentence each: did it work, is it safe, is the architecture still there. These sentences are not new item numbers |

A passing quiz means the thirteen trigger phrases do not collide. It does not start an assistant, and it does not prove a live chat will pick the right skill.

## Install

Using these skills needs no Python, Node, or any other runtime. Put the folders where the assistant scans. Installing them does not run the steps.

Clone this catalog, then copy **from its root**. The root contains `NAVIGATION.md` and `skills/`. The catalog and the directory an assistant scans are not the same tree.

The assistant scans a directory named `skills`. `NAVIGATION.md` stays in the parent of that directory. Links inside a skill to `../../NAVIGATION.md` and `../../docs/five-checks.md` point at that parent.

```text
<parent>/
  NAVIGATION.md
  docs/five-checks.md
  docs/check-routing.ps1
  docs/routing.json
  skills/<skill-name>/SKILL.md
```

`<parent>` is one of the eight paths below. The relative placement is the same for all eight. A scan directory with another name, or another depth, is outside these eight.

| Location | Who sees it |
| --- | --- |
| `.agents/skills/`, `.cursor/skills/`, `.claude/skills/`, or `.codex/skills/` inside a project | That project |
| `~/.agents/skills/`, `~/.cursor/skills/`, `~/.claude/skills/`, or `~/.codex/skills/` | Projects on this machine |

Copy these together:

- The complete skill folders under `skills/`, including dotfiles inside them
- `NAVIGATION.md` to `<parent>/NAVIGATION.md`
- `docs/five-checks.md` to `<parent>/docs/five-checks.md`
- `scripts/check-routing.ps1` to `<parent>/docs/check-routing.ps1`
- `evals/routing.json` to `<parent>/docs/routing.json`

A project's own documents come from the templates in `agent-constraint-docs`. This repository's [`AGENTS.md`](AGENTS.md) and [`docs/approvals.md`](docs/approvals.md) stay here: the first is this catalog's pointer for assistants, the second is this catalog's own approval log. A project's usage record stays at that project's root. It does not go into `<parent>`, and it does not go into a global skills directory.

Check for conflicts with the navigation file, guide, routing script, quiz and thirteen skill directories before copying. Use trusted ordinary directories. Start in an empty location and follow the [update procedure](docs/five-checks.md) for existing installations.

The two installation examples were checked in temporary directories on Windows using Git Bash and PowerShell. This covers the files copied and conflict handling. Loading in an active agent, `$skill-installer` and cloud sync remain unverified.

Run it from this repository's root. `PARENT` is the parent directory, not the `skills` directory itself.

<details>
<summary>First install (bash; stops when a name is already there)</summary>

```bash
PARENT=/absolute/path/to/project/.agents

set -eu
names="skill-orchestrator architecture-from-idea agent-constraint-docs vibe-coding-loop project-essentials architecture-guardrails debug-with-logs always-on-agents stitch-ui llm-chat-harness ai-action-safety real-model-evaluation data-recovery-drill"
for dir in "$PARENT" "$PARENT/docs" "$PARENT/skills"; do
  if [ -L "$dir" ] || { [ -e "$dir" ] && [ ! -d "$dir" ]; }; then
    echo "STOP: $dir"
    exit 1
  fi
done
for src in NAVIGATION.md docs/five-checks.md scripts/check-routing.ps1 evals/routing.json; do
  [ -f "$src" ] || exit 1
done
for file in NAVIGATION.md docs/five-checks.md docs/check-routing.ps1 docs/routing.json; do
  if [ -e "$PARENT/$file" ] || [ -L "$PARENT/$file" ]; then
    echo "STOP: $file already exists."
    exit 1
  fi
done
for name in $names; do
  [ -f "skills/$name/SKILL.md" ] || exit 1
  if [ -e "$PARENT/skills/$name" ] || [ -L "$PARENT/skills/$name" ]; then
    echo "STOP: $name already exists."
    exit 1
  fi
done
mkdir -p "$PARENT/skills" "$PARENT/docs"
for name in $names; do cp -R "skills/$name" "$PARENT/skills/"; done
cp NAVIGATION.md "$PARENT/NAVIGATION.md"
cp docs/five-checks.md "$PARENT/docs/five-checks.md"
cp scripts/check-routing.ps1 "$PARENT/docs/check-routing.ps1"
cp evals/routing.json "$PARENT/docs/routing.json"
```

</details>

<details>
<summary>First install (PowerShell; the same stop rules)</summary>

For existing installations use the [update procedure](docs/five-checks.md).

Run it from this repository's root. Change `$PARENT` to your parent directory.

```powershell
$PARENT = "$env:USERPROFILE\.agents"

$ErrorActionPreference = "Stop"
$skillsDir = Join-Path $PARENT "skills"
foreach ($dir in @($PARENT, $skillsDir, (Join-Path $PARENT "docs"))) {
  $existing = Get-Item -LiteralPath $dir -Force -ErrorAction SilentlyContinue
  if ($existing -and (!$existing.PSIsContainer -or ($existing.Attributes -band [IO.FileAttributes]::ReparsePoint))) {
    throw "STOP: $dir"
  }
}
foreach ($src in "NAVIGATION.md","docs/five-checks.md","scripts/check-routing.ps1","evals/routing.json") {
  if (!(Test-Path -LiteralPath $src -PathType Leaf)) { throw "Missing $src" }
}
foreach ($file in "NAVIGATION.md","docs/five-checks.md","docs/check-routing.ps1","docs/routing.json") {
  if (Test-Path -LiteralPath (Join-Path $PARENT $file)) { throw "STOP: $file already exists." }
}
$names = @(
  "skill-orchestrator",
  "architecture-from-idea", "agent-constraint-docs", "vibe-coding-loop",
  "project-essentials", "architecture-guardrails", "debug-with-logs",
  "always-on-agents", "stitch-ui", "llm-chat-harness", "ai-action-safety", "real-model-evaluation", "data-recovery-drill"
)
foreach ($name in $names) {
  if (!(Test-Path -LiteralPath "skills/$name/SKILL.md" -PathType Leaf)) { throw "Missing $name" }
  if (Test-Path -LiteralPath (Join-Path $skillsDir $name)) {
    Write-Output "STOP: $PARENT\skills\$name already exists. Not merging."
    exit 1
  }
}
New-Item -ItemType Directory -Force -Path $skillsDir, (Join-Path $PARENT "docs") | Out-Null
foreach ($name in $names) {
  Copy-Item -LiteralPath "skills/$name" -Destination (Join-Path $skillsDir $name) -Recurse
}
Copy-Item -LiteralPath "NAVIGATION.md" -Destination (Join-Path $PARENT "NAVIGATION.md")
Copy-Item -LiteralPath "docs\five-checks.md" -Destination (Join-Path $PARENT "docs\five-checks.md")
Copy-Item -LiteralPath "scripts\check-routing.ps1" -Destination (Join-Path $PARENT "docs\check-routing.ps1")
Copy-Item -LiteralPath "evals\routing.json" -Destination (Join-Path $PARENT "docs\routing.json")
```

</details>

Copying a single skill still needs `NAVIGATION.md` in that same parent, or the links inside the skill do not resolve. Links in `NAVIGATION.md` to skills you did not copy will not resolve either.

### Cursor

From the [Cursor Agent Skills docs](https://cursor.com/docs/skills). Inside a project, use `.cursor/skills/` or `.agents/skills/`. For every project on this machine, use `~/.cursor/skills/` or `~/.agents/skills/`. For compatibility, Cursor also reads `.claude/skills/` and `.codex/skills/`. Type `/` in Agent chat and search for a skill name to run it by hand.

Cursor does not import this repo from a GitHub URL alone. Its "From GitHub Repository" import needs a `.cursor-plugin/marketplace.json`, which this repo does not have. Skills in `~/.cursor/skills/` reach Cloud Agents only after you sync them; see the Cursor docs. This repo has not checked that sync.

### Claude Code

From the [Claude Code skills docs](https://code.claude.com/docs/en/skills). Inside a project, use `.claude/skills/<name>/SKILL.md` and commit it so the team gets it. For every project on this machine, use `~/.claude/skills/<name>/SKILL.md`. Claude picks a skill from its `description`, or you can run `/architecture-from-idea` directly.

### Codex

From the [Build skills docs](https://learn.chatgpt.com/docs/build-skills). `.agents/skills/` in a repo is scanned from the working directory up to the repository root. `~/.agents/skills/` is available in any repository. You can also ask the built-in `$skill-installer` to download skills. Mention a skill with `$`, or run `/skills`. Restart Codex if a new skill does not appear. This repo has not been checked through `$skill-installer`.

### Other assistants

Put each complete skill folder wherever that product's documentation says it reads `SKILL.md` folders, and keep `NAVIGATION.md` in the parent of `skills`. Skills do not move between products by themselves.

## Logs and machine checks

Without logs, a failing test is a guess. The architecture step therefore decides the logs up front: structured, leveled, one `request_id` through every layer, and no secrets or personal data. The field list is [`LOGGING.md`](skills/architecture-from-idea/LOGGING.md). When something breaks, `debug-with-logs` uses that id to find the layer. [`LOGS.md`](skills/debug-with-logs/LOGS.md) lists the minimum fields, and where logs live for web, server, browser extension, desktop, command line, iOS, Android, React Native, and Flutter.

A rule that lives only in a document can only ask the assistant to stop and report. What actually blocks a merge is a required CI check, a hook, and branch protection. Files you can copy into a project are in [`templates/project/`](skills/architecture-guardrails/templates/project/). Setup, which item each check covers, how to turn on branch protection, and how to prove a deliberate violation is rejected, are in [`recipes/mandatory-gates.md`](skills/architecture-guardrails/recipes/mandatory-gates.md). If the project already has a file of the same name, merge into it. A straight overwrite drops the project's own settings.

| File to put in the project | What it does |
| --- | --- |
| `scripts/check`, and `scripts/check.ps1` for Windows | One command runs the machine-checkable items for the tier. If a MUST fails, the exit code is not 0 |
| `scripts/check.conf` | The tier, whether real user data is stored, whether other people can reach it, and the run, test, and install commands |
| `.pre-commit-config.yaml` | Secret scan and a fast check before each commit |
| `.github/workflows/ci.yml` | On every pull request and every push to `main`, runs `scripts/check --ci` |
| `scripts/agent-stop-hook`, plus `.claude/settings.json`, `.cursor/hooks.json`, and `.codex/hooks.json` | Runs the check when the assistant tries to stop |
| `.cursor/rules/mandatory.mdc` | Cursor reads this every time. It points at the mandatory section of the project's `AGENTS.md` |

The limits, stated as they are:

- The checks are heuristic. They miss cases, and they false-alarm. Only part of M-01 through M-06, M-08, and M-09 can be checked by a machine. The rest stay on the gate table and in review. A check that is not wired into CI is not "already enforced".
- `git commit --no-verify` skips the pre-commit check. A red CI check blocks the merge after branch protection marks it required and does not allow administrators to bypass it.
- The three stop hooks differ (checked against each product's docs): Claude Code and Codex can send the assistant back to keep editing when the check fails. After Claude Code blocks this way 8 times in a row with no tool call in between, the next stop is allowed. Cursor's stop hook cannot block the stop. It can only post a follow-up message, at most 5 times by default. The hook script is bash. How these three assistants run it on Windows is not tested in the template. `check.ps1` was tested on PowerShell 7 on Linux, and was not tested on Windows PowerShell 5.1.
- What is still unchecked in a real environment is [issue #8](https://github.com/wisdom-km/agent-skills/issues/8): whether the hooks fire in a live assistant session; whether `check.ps1` runs on Windows PowerShell 5.1; whether CI passes on real GitHub Actions; whether branch protection blocks a merge in a real repository.

## Repository layout

```text
skills/<skill-name>/SKILL.md     steps for the assistant
skills/stitch-ui/mcp-setup.md     how to connect Stitch MCP; Chinese twin is mcp-setup.zh-CN.md
NAVIGATION.md                     how the skills relate
docs/five-checks.md               how to use the five door habits
docs/approvals.md                 this catalog's own approval log; it stays in this repo
evals/behavior.md                 cross-domain behavior checks
evals/routing.json                the thirteen routing-quiz sentences
scripts/check-routing.ps1         runs those thirteen sentences
AGENTS.md                         this catalog's pointer for assistants; it stays in this repo
README.md
README.zh-CN.md
LICENSE
```

## Good to know

- The skills borrow ideas from public engineering guidance: Microsoft Engineering Fundamentals, Software Engineering at Google, the Google SRE launch checklist, OpenAI's harness engineering post, Claude Code best practices, DORA, NIST SSDF, and OWASP ASVS. Sources are listed in `MANDATORY.md` section 10. They are not an official standard of any of those organizations.
- The documents that belong in an application repo are the ones the skills generate: `AGENTS.md`, PRD, ARCHITECTURE, and RULES. The skill text stays in the skills directory.

## Contributing

Issues and pull requests are welcome: unclear steps, broken links, a check that misfires, or a README line that no longer matches the files.

- One folder per skill under `skills/`. The folder name matches `name` in `SKILL.md`.
- The `description` says when to use the skill. The assistant uses it to decide whether to open the skill. Keep the Chinese trigger phrases in `description`.
- Reference helper files with relative paths from `SKILL.md`.
- Mark anything you have not checked as unverified.
- Keep secrets and real personal data out of examples.
- A new skill is a new folder under `skills/`. If you know how it relates to the others, add a row to [`NAVIGATION.md`](NAVIGATION.md). If you do not know, leave the relationship unknown.
- A project's usage status stays in that project's `SKILL_MAP.md` and `SKILL_MAP.html`.

## License

[MIT](LICENSE) © 2026 wisdom-km
