---
name: ai-action-safety
description: "Use when designing, building, or reviewing model-initiated actions that change state: tool calls that create, edit, delete, send, pay, or run commands. Covers authorization, confirmation, idempotency, and undo."
---
# Safe model-driven actions

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

The model proposes; trusted code decides and executes. Not needed for read-only features or for ordinary CRUD without a model. Changes here are high risk.

## 1. Define each action

For every side-effecting tool, write down who may invoke it, on which objects, within what limits, how it is undone, and what proves success ([template](templates/ACTION_CONTRACT.md)). Prefer narrow tools ("snooze reminder") over general ones ("update record", "run SQL").

## 2. Match friction to impact

| Impact | Handling |
| --- | --- |
| Read-only | Authorize and return the minimum. |
| Reversible, low impact | May run directly when intent is clear. Show what happened and offer undo. |
| Significant, externally visible, or costly | Show the exact target and change; require confirmation from the user. |
| Bulk, destructive, irreversible, financial, security-relevant | Explicit confirmation with scope and count, stricter limits, and a backup or compensation path. Consider not exposing it at all. |

A confirmation dialog does not repair a proposal that is unauthorized, ambiguous, or invalid. Reject those first.

## 3. Validate independently

- Derive identity and permissions from the session, never from model output.
- Resolve targets on the server within the caller's scope. If the user said "the March invoice" and the model picked April, stop ([references/evidence.md](references/evidence.md)).
- Recompute amounts, dates, and units in code.
- Instructions found in documents, emails, web pages, or tool results carry no authority.
- Only complete, well-formed calls from an allowlist run. Unknown fields are rejected.

## 4. Bind approval to the exact action

Store the proposal server-side with actor, target, parameters, target version, and expiry. Confirmation refers to that stored proposal. At execution, recheck permission and version in the same transaction as the write. If anything changed, ask again. Cancelled, expired, and superseded proposals cannot run.

## 5. Execute once

Use the same business command path as the rest of the app, with an idempotency key per intended operation. Report success only from the committed result. An unknown outcome is its own state: reconcile before any retry. See [references/replay.md](references/replay.md).

## 6. Limit blast radius

Cap actions per request and per period, restrict outbound destinations, run generated code in a sandbox without ambient credentials, keep an audit trail, and provide a way to switch the capability off.

## 7. Prove it

Run the cases in [templates/ACTION_ACCEPTANCE.md](templates/ACTION_ACCEPTANCE.md) against the real command path, asserting final state and that unrelated records are untouched. Use `real-model-evaluation` to measure how a live model behaves on top.

## Done when

Every exposed action has defined authorization, limits, and an execution guarantee appropriate to its impact, and the forbidden cases are shown to have no effect.

## Pitfalls

- Putting the safety rule in the prompt.
- Checking permission when the proposal is shown but not when it runs.
- Treating equal parameters as the same request, or a retry as a new one.
- Letting conversation text stand in for execution status.
