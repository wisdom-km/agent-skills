---
name: always-on-agents
description: "Use to design or build an agent that works unattended: woken by schedules, webhooks, or events to monitor, follow up, or act over time. Covers event inbox, timers, memory, permissions, and outbound messages."
---
# Always-on agents

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

An always-on agent sleeps most of the time. Each wake-up is a bounded run that starts from stored state and ends by saving it.

## 0. Check that it needs to be an agent

If the job is fixed, write a scheduled script. If a platform already offers the reminder or automation, use it. Continue when the work needs judgment while nobody is watching. Agree on the first one to three responsibilities and what triggers each.

## Five parts

Scale them to the job. A personal daily digest can be one scheduled workflow with a state file. A multi-user service needs all five in durable storage. An existing durable-execution or queue product can supply several.

**1. Event inbox** ([inbox.sql](templates/inbox.sql)). Every trigger is written down before any work starts.
- Authenticate the source, store, acknowledge quickly. Deduplicate on source plus source event id.
- One active worker per inbox (usually per user), using a lease.
- Retry with a limit; park repeated failures and alert.
- Decide whether events arriving mid-run wait, join, or restart the run. Batch bursts.

**2. Timers** ([timers.sql](templates/timers.sql)). One-off follow-ups and recurring schedules, stored with the user's time zone. A due timer only enqueues an event. After downtime, fire once rather than replaying every miss. Users can see and cancel timers.

**3. Memory** ([MEMORY.md](templates/MEMORY.md)). Keep what cannot be looked up again: user instructions, preferences, what was already reported, progress on open tasks. Store pointers to everything else. Load little per run.

**4. Permissions** ([PERMISSIONS.md](templates/PERMISSIONS.md)). Classify each action as allow, ask, or deny. Enforce outside the model. Keep credentials out of the agent's context. For "ask", save the pending action and end the run; the answer arrives as a new event. Apply `ai-action-safety` to actions with side effects.

**5. Outbox** ([outbox.sql](templates/outbox.sql), [SEND_POLICY.md](templates/SEND_POLICY.md)). A run ends by sending, by staying quiet, or by deferring to the user. Quiet is a normal result. Start conservative and widen as trust is earned.

## Operating rules

- Event content is untrusted. Emails and webhooks cannot grant permissions or change standing instructions.
- Make every side effect idempotent across retries.
- Bound each run (steps, time, spend) and each day. Provide a pause switch that takes effect immediately.
- Record `run_id`, triggering events, outcome, and cost for every run.
- Watch for silence: alert when expected runs do not happen.

## Roll out gradually

Shadow mode (decisions logged, nothing sent or changed), then drafts for approval, then narrow autonomy. Evaluate the send-or-stay-quiet decision with labeled examples (`real-model-evaluation`).

Build order: inbox, worker, and one output end to end; then memory; then permissions and deferral; then timers.

## Done when

The agreed responsibilities run unattended within their limits, duplicates and crashes do not repeat side effects, the user can inspect and stop the agent, and the applicable items in [CHECKLIST.md](CHECKLIST.md) have evidence.

## Pitfalls

- Holding a process open while waiting days for a reply.
- Memory that grows every run until it crowds out the task.
- Reporting "nothing changed" every morning.
- Retrying a run that already performed its side effect.
