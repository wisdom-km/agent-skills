# Mandatory items and gates (single source of truth)

Other skills cite these IDs (R-x, M-xx, G0-G3) and do not restate them. Section numbers 1-10 are stable.

This file is an instruction to an agent, so it can be ignored. Only CI, branch protection, and hooks actually block. Templates for that machine layer are in `architecture-guardrails` (`templates/project/`). Until they are wired into CI, treat nothing here as machine-enforced.

## 1. Notation

- **MUST**: if unmet, stop. Do not say done, merge, or release. The only exception is a recorded waiver (section 7).
- **SHOULD**: report the status; a failure does not block.
- **-**: does not apply at this tier.
- **[D]** real data: the project stores real user data (database, user files, local storage).
- **[P]** others can use it. [P] is true when either applies:
  - **[P-dist]** distributed: other people install or receive the software.
  - **[P-net]** networked: the project exposes a service, API, or site that others can reach.
- A conditional item applies even to a prototype when its condition holds.

## 2. Tiers and change risk

Project tier (chosen in `architecture-from-idea`):

- **demo** (prototype): answers one question, then is thrown away.
- **tracer** (tracer bullet): the thinnest real end-to-end path, kept as the skeleton.
- **long**: will evolve, ship, or be changed by several people or agents.

If the tier is unknown, infer it from the repository and the request and say what you assumed. Ask only when the evidence conflicts. If you cannot ask, use **tracer** and note "tier unconfirmed, using tracer".

Change risk scales how much process one change gets. The tier sets the bar for the project; risk sets the bar for this diff.

| Risk | Examples | Process |
| --- | --- | --- |
| **low** | Copy, comments, styling, docs, config values with no security effect, a local refactor covered by tests | Relevant checks only. One line of evidence: command, exit code, commit. No gate table. |
| **standard** | A feature or bug fix inside existing boundaries | `scripts/check` (or the project's full check) plus the items this diff touches. |
| **high** | Stored data or schema, auth and permissions, money, secrets, public API, build or release pipeline, the gates themselves, model-driven writes | Full gate table, independent review, and the matching specialist skill. |

When unsure between two levels, take the higher. A low-risk label never skips a check the project itself requires, and red lines apply at every level.

## 3. Red lines (cannot be waived)

| ID | Red line | Related |
| --- | --- | --- |
| R-1 | No secrets in the repository, logs, or prompts | M-03 |
| R-2 | No irreversible operation on real user data (delete, overwrite, restructure) without a backup | M-11 |
| R-3 | Never fabricate test or check results, including gate evidence | M-06, every PASS |

If the user insists on crossing one: stop, explain the risk, and do only the reversible part.

## 4. Matrix

| ID | Item | demo | tracer | long | Gates |
| --- | --- | --- | --- | --- | --- |
| M-01 | Version control | MUST: git, commit each working step | MUST: + feature branch and PR | MUST: + protected main, PR only | G0 G1 G2 |
| M-02 | One command to run, one to test, both in README | MUST: run command; README names the tier | MUST: + a fresh session can run it from README alone | MUST: + CI passes in a clean environment | G0 G3 |
| M-03 | Secrets out of code; `.env` ignored; `.env.example` | MUST (R-1) | MUST: + secret scan before commit or in CI | MUST: + remote push protection | G0 G1 G2 |
| M-04 | Runtime logging | MUST: errors with context in one place, no secrets | MUST: structured logs with a correlation id on the main path; one deliberate failure drill | MUST: + machine-checked logging rules, error-path tests | G0 G1 |
| M-05 | Error handling | MUST: no swallowed errors; user sees a message | MUST: + plain message with an error id; no stack traces shown | MUST: + global handler, fail closed, error-path tests | G1 |
| M-06 | Automated tests | SHOULD: one repeatable smoke check. An existing test that fails blocks | MUST: smoke + a regression test per bug | MUST: core unit, contract, regression, a few end-to-end | G1 G2 G3 |
| M-07 | Review | MUST: explain what changed, why, and what it may affect | MUST: independent review against the spec | MUST: + human review for secrets, data, permissions, gates | G1 (demo) G2 |
| M-08 | CI on every PR | SHOULD | MUST | MUST: + required status check | G2 |
| M-09 | Pinned dependencies | MUST: lockfile committed | MUST: + CI installs from it | MUST: + audit before release, automated security updates | G0 G2 G3 |
| M-10 | Security basics (`essentials/security-basics.md`) | [P] MUST | [P] MUST | [P] MUST; ASVS L1 self-check SHOULD | G0 G3 |
| M-11 | Data safety (`essentials/data-safety.md`) | [D] MUST: at least R-2 | [D] MUST | [D] MUST: + reversible migrations run in CI | G0 G3 |
| M-12 | Decision and architecture notes | SHOULD: one line per decision | MUST: + allowed dependencies and a note on the first path | MUST: architecture, rules, ADRs updated with the code | G0 G2 |
| M-13 | Version, changelog, rollback | - | SHOULD | MUST | G3 |
| M-14 | Health check and error reporting | - | SHOULD | [P-net] MUST health check; [P] MUST error reporting without personal data | G3 |
| M-15 | Accessibility and localization | - | - | [P] SHOULD when there is a public UI | G3 |

Without PRs, check G2 items together with G1 before each commit.

### Evidence

Evidence is a command with its exit code, a commit, a file path, a log line, or a screenshot. "Should be fine" and "all tests pass" are not evidence.

| ID | What PASS needs |
| --- | --- |
| M-01 | Commit for this task; for long, branch protection output |
| M-02 | README command run in a fresh shell, with exit code |
| M-03 | `.env` untracked and ignored; scan command and exit code |
| M-04 | Log from a deliberate failure, found by its correlation id |
| M-05 | Search showing no empty catch; the message a user sees |
| M-06 | Test command and exit code; the regression test failing before the fix |
| M-07 | Review verdict; human approval for sensitive changes on long |
| M-08 | Link and result of the CI run |
| M-09 | Tracked lockfile, install command, audit output |
| M-10 | Status per item in `security-basics.md` |
| M-11 | Backup location, latest restore record, migration path |
| M-12 | Paths of the decision and architecture notes |
| M-13 | Before release: version, changelog entry, rollback steps. After release: the tag |
| M-14 | Health response; one scrubbed error report |
| M-15 | Result per basic accessibility check |

**Binding to a commit.** Evidence names the full SHA of the source that was tested. Committing the evidence itself does not invalidate it: a later commit that only touches evidence, docs, or changelog files still counts, and `git diff --stat <tested>..HEAD` shows that. Any other change means rechecking the affected items and whatever the project always runs. Unchanged evidence may be reused with its baseline SHA and a reason. Never copy an all-green table onto new code.

- A claim about a specific system (an OS, a device) must be run on that system. Emulators and other hosts do not substitute.
- A model saying "I clicked it" is not a click. An artifact existing is not proof it ran or looks right.
- Strip secrets, tokens, auth headers, and personal data from pasted logs.

## 5. Gates

| Gate | When | If unmet |
| --- | --- | --- |
| G0 start | New project, after choosing the tier and before the first business code | Fill the G0 gaps first |
| G1 task done | Before calling a coding task done | Report "not met: M-xx" |
| G2 merge | Before merging to main | Do not merge |
| G3 release | Before others first use it and before every release | Do not release |

Check only the items listed for that gate.

**Existing projects.** Do not block work on an inherited codebase behind G0. Record the gaps once, then apply gates to new and changed code. Introduce new machine checks in observe mode (warn only) before enforcing. Red lines apply immediately.

**G3 has two phases.**

1. *Pre-release* checks everything that can be true before publishing: tests on the release commit, version, changelog, rollback plan, artifact built from that commit. Passing this phase authorizes the release.
2. *Post-release* checks what can only exist afterwards: the tag points at the tested commit, and the downloaded artifact matches the verified digest. A failure here means pull or fix the release.

Do not mark a post-release item FAIL during pre-release.

## 6. Gate report

Template: [templates/GATE_REPORT.md](templates/GATE_REPORT.md).

Statuses: **PASS / FAIL / BLOCKED / WAIVED / N/A**.

- **PASS** needs the evidence in section 4.
- **FAIL**: checked and not met, or not checked although it could have been.
- **BLOCKED**: could not be checked because of missing permission, approval, network, or environment. State the blocker. It blocks exactly like FAIL but does not claim the product is broken.
- **WAIVED** needs a waiver id (W-xxx).
- **N/A** needs a reason: the tier says "-", the condition is false, or the item has nothing to apply to (no third-party dependencies, no runtime configuration, no UI, a library with no process to run). N/A is never a way around an inconvenient check.

Any MUST at FAIL or BLOCKED: the verdict is "not met (M-xx)", with the fix. List SHOULD failures and continue.

**Keep reports short.** Project-level items that `scripts/check` covers are cited once ("`scripts/check` exit 0 at <sha>") instead of being copied row by row. Spell out only manual items, items this diff touches, and anything that is not PASS. Put the report in the PR description; store it under `docs/evidence/` only when the project asks for that.

A change must not weaken the check that judges it. Propose gate changes separately.

## 7. Waivers

- Only the user can waive an item, explicitly. The agent never decides "not needed this time".
- Before recording, state the risk in one plain sentence. If the user seems unfamiliar with the consequence, confirm they still want it.
- Record in `docs/WAIVERS.md` ([template](templates/WAIVERS.md)): id, time, the user's exact words, item, reason, risk, and an expiry date (YYYY-MM-DD) or condition. Unrecorded waivers do not exist.
- On long, each waiver also gets an ADR.
- Waived items stay visible as WAIVED. After expiry the item is MUST again; `scripts/check` enforces dated expiry.
- R-1 to R-3 cannot be waived. Being blocked is not a waiver.

## 8. Making gates independent of which skill loaded

1. Every skill carries one line pointing here.
2. The project's `AGENTS.md` has a short "Mandatory items" section: tier, conditions, full check command, waiver file, and "no done while a MUST is unmet". `CLAUDE.md` can import it with `@AGENTS.md`.
3. Machine layer: required CI checks, branch protection, pre-commit, agent hooks.

## 9. What machines check

`scripts/check` reads `scripts/check.conf`, derives each level from the tier, and exits 1 when a MUST fails. It covers M-01 to M-06, M-08, and M-09 where a script can, and prints MANUAL for the rest. See `architecture-guardrails` `recipes/mandatory-gates.md`.

Agent stop hooks can send the agent back to work, but they can be disabled or bypassed. The hard stop remains a required CI check with branch protection.

## 10. Sources

Ideas only, in our own words: Microsoft Engineering Fundamentals Checklist and SDL; Software Engineering at Google (review, CI); Google SRE launch checklist; OpenAI harness engineering; Anthropic Claude Code best practices and verification writing; DORA capabilities; NIST SSDF SP 800-218; OWASP ASVS; The Twelve-Factor App. Links are in the repository's `docs/sources.md`.
