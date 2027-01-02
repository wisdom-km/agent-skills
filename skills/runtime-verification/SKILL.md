---
name: runtime-verification
description: "Use to prove the running app really works end to end, or to set up a reusable way for agents to launch it, drive user flows, and capture evidence such as screenshots, output, and logs."
---
# Runtime verification

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Show that the product works from the outside, the way a user meets it.

## When verifying a change

1. Look for the project's own verification skill or instructions and follow them. If none exist, use the steps below and consider creating one.
2. Build and launch the exact code under test. Confirm the running instance is that build (version, commit, or a visible change).
3. Drive the affected flow through the real interface: browser, device, simulator, HTTP API, or CLI.
4. Check the result in every place it should appear: screen, stored data, side effects, logs. Also check one nearby thing that must not have changed.
5. Cover the main path plus the riskiest failure path.
6. Capture evidence and clean up what you started.

## Evidence

Record the commit, environment, steps, expected and actual result, and the artifact (screenshot, response body, output, log excerpt). Say which level it reached:

| Level | Means |
| --- | --- |
| Automated test | Code called in a test runner |
| Running app, simulated | Real app on a simulator, emulator, or with fake services |
| Running app, real | Real device, real services, production-like configuration |

Do not describe one level as another. If the needed environment is unavailable, verify what you can and mark the rest BLOCKED.

## Creating a project verification skill

Worth doing once the app has a main flow that will be changed repeatedly. Put it where the team's agents will find it, for example `.agents/skills/verify/`, using [templates/VERIFY.md](templates/VERIFY.md). It has five parts:

1. **Launch**: exact command, readiness signal, and how to stop it.
2. **Doctor**: a read-only check that the instance is healthy and is the right build.
3. **Drive**: how to operate it, with stable selectors or commands. See [references/drivers.md](references/drivers.md).
4. **Evidence**: what to capture and where to put it.
5. **Cleanup**: stop started processes and remove test data, keeping the evidence.

Add a feature map ([templates/FEATURES.md](templates/FEATURES.md)): each user-facing feature, how to reach it, how to exercise it, and what success looks like. Start with the three to five flows that matter most.

Prove the new skill by following it literally once, end to end. Link it from `AGENTS.md`.

## Upkeep

When a flow changes, update the feature map in the same change. If verification fails because the map is stale, fix the map; if the product regressed, report that instead of editing the map to match.

## Safety

Use test accounts and disposable data. Do not drive production, send real messages, or spend money without explicit approval. Prefer an isolated instance so you do not disturb the user's own session.

## Done when

The claim is backed by evidence from the running product at a stated level, or the gap is named.

## Pitfalls

- Testing an old server still running on the port.
- Checking that a page rendered rather than that the action had its effect.
- Reaching internal state directly and calling it an end-to-end test.
- Screenshots taken before loading finished.
