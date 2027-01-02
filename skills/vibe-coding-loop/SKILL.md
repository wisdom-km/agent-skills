---
name: vibe-coding-loop
description: "Use to implement a feature, change behavior, or land a fix: scope the task, plan, write the code, verify it in the running product, review, and commit with evidence."
---
# Implementation loop

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Take one change from request to verified commit. Scale every step to the change's risk (MANDATORY.md section 2).

## 1. Scope

Know four things before editing. For small work they can stay in your head.

- **Goal**: the observable outcome.
- **Context**: relevant files and an existing feature to imitate.
- **Constraints**: what stays untouched.
- **Done when**: how you will check it.

Read the project's instructions and the code on this path. If there are no instructions, infer tier and conditions from the repository and continue; do not block an ordinary change on missing docs. If the cause of a bug is still unknown, use `debug-with-logs` first.

## 2. Plan in proportion

| Change | Plan |
| --- | --- |
| Clear and local | None. Do it. |
| Spans modules or has a real design choice | Trace how data flows today, then state which files change and how you will verify. |
| Spans sessions, or is high risk | Write a self-contained plan (`agent-constraint-docs` `templates/EXEC-PLAN.md`) and get agreement. |

## 3. Build one slice at a time

- Finish a vertical slice before starting the next. Leave the tree in a working, committed state.
- Imitate the best existing example in the repository. Put business rules in the core and keep new dependencies inside the allowed directions.
- Prefer the smallest change that solves the problem. Do not refactor unrelated code in the same commit, and do not add abstractions for imagined needs.
- When a change crosses a new boundary (entry point, adapter, external call), log there with the correlation id. Log each error once, with context.
- Validate input at the boundary. Untrusted input never reaches paths, queries, shell, or HTML unchecked.
- Before touching real stored data, make a backup and confirm it is readable.
- For unfamiliar or risky ground, scan the matching pitfalls in `skill-orchestrator` `pitfalls/README.md`.
- Bring in a specialist only when its condition holds: `llm-chat-harness` for model-powered features, `ai-action-safety` when model output writes state, `stitch-ui` when the screen comes from a Stitch design.

### Keep it lean while coding

These cost little now and a lot later:

- No unbounded work: paginate queries, stream large files, cap caches, queues, logs, and retries.
- No I/O inside loops over items; batch or join.
- Do not load, copy, or store data nobody reads. Store large payloads once.
- Check the size cost of a new dependency or asset before adding it.
- Keep expensive work off the startup path and the UI thread.

If the project has budgets, report the delta for changes that plausibly move them. For a dedicated optimization effort use `optimize-speed-and-size`.

## 4. Verify

- Run the project's full check (`scripts/check` or its equivalent). Keep the command, exit code, and commit.
- Exercise the change the way a user would. Use the project's verification skill or `runtime-verification`. Unit tests alone do not show that a feature works.
- For UI, look at the rendered result. For a Stitch screen, attach the screenshots `stitch-ui` requires to the G1 evidence.
- Add tests for new behavior and a regression test for each fix. See [tests](../project-essentials/essentials/tests.md).
- If you added logging, trigger one failure and find it by its id.

A failing check stays failed. Rerun once only to tell flakiness from a real failure. Never skip hooks, delete a test, or loosen a check to get through. If a check cannot run, mark it BLOCKED with the reason.

## 5. Review

Read your own diff before committing. From tracer up, and for any high-risk change, get an independent review with `independent-code-review`, covering correctness, safety, and whether the architecture is intact.

Check that docs still match: README, commands, log events, backup coverage for any new stored file.

## 6. Close the gate

| Risk | Evidence |
| --- | --- |
| low | One line: what was checked, command, exit code, commit. |
| standard | The full check result plus the G1 items this diff touches. |
| high | Full G1 report ([template](../project-essentials/templates/GATE_REPORT.md)), then G2 before merging. |

Any MUST at FAIL or BLOCKED means "not met (M-xx)": say what fixes it and offer to do it. Merging follows the project's rules.

Then report to the user: what works now, how it was checked, what was not checked. For a non-technical reader, say it in plain words and keep IDs in the PR.

## 7. Learn from repeats

When the same mistake happens twice, fix the environment: a line in the project docs, or better a check (`architecture-guardrails`). If logs could not explain a bug, add the missing event in the same change.

## Long or unattended runs

Before starting, be able to answer: what done looks like, how the work checks itself, what it may touch, what stops it (attempts, time, money), and who accepts the result. Keep a progress file. If the same check fails after three fix attempts, stop and ask.

## Done when

The outcome works in the running product, the required checks pass on the committed code, and the evidence matches the risk.

## Pitfalls

- Declaring done from the amount of progress made rather than from the acceptance check.
- Several half-finished slices in one session.
- Quietly rewriting acceptance criteria or expected test values to match the output.
- Hiding a removed feature's button while its data path and jobs keep running.
