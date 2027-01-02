---
name: llm-chat-harness
description: "Use to build or fix an LLM-powered feature in an application: chat assistant, extraction, summarization, classification, retrieval (RAG), or tool calling. Covers prompts, context, streaming, failures, and cost."
---
# LLM-powered features

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Put a model where judgment over language is needed, and keep everything else in ordinary code.

## 1. Decide what the model does

- If rules or a query can do it, do that. A fixed workflow of model calls is easier to control than an open-ended agent; use the simplest shape that works.
- Split the job: code computes facts, counts, permissions, and dates; the model interprets, selects, and phrases.
- Define what happens when the model is wrong, slow, or unavailable. The core task should degrade gracefully.
- Write ten or so realistic examples with expected outcomes before tuning the prompt.

## 2. Route requests

A local fast path is fine for a few unambiguous inputs (exact commands, standalone pleasantries). Match exactly, check pending conversation state first, and never let keyword matching swallow real questions. If each new phrasing needs another rule, move interpretation to the model with tools.

## 3. Context and prompts

- Give the smallest context that contains what is needed. Compute aggregates in code with the same functions the UI uses.
- Keep stable instructions and tool definitions first so provider prompt caching applies; put per-request data last.
- Delimit data from instructions. Mark retrieved and user-supplied content as untrusted.
- State the goal, the constraints, and what to do when information is missing. A few varied examples beat rigid templates.
- Keep prompts in versioned files, not scattered strings. See [references/prompt-blueprint.md](references/prompt-blueprint.md).
- For retrieval and tools see [references/retrieval-and-tools.md](references/retrieval-and-tools.md).

## 4. Treat output as untrusted

- Prefer schema-constrained output and still validate it. Check business facts in code.
- Never pass output directly into queries, shell, file paths, or raw HTML.
- If output can change state or reach other people, apply `ai-action-safety`.
- Enforce access control in code. Anything placed in the context can leak to the user.

## 5. Engineer the call

- Keep provider keys on a server you control. Put the provider behind a narrow interface; keep model names in configuration.
- Set timeouts, token limits, per-user rate limits, and a spend cap.
- Check the finish reason. Handle empty output, refusal, truncation, malformed structure, rate limiting, and mid-stream disconnects.
- Retry only transient failures, with backoff and a cap, and only when no side effect may have occurred.
- Never execute a partial tool call. Keep failed or partial turns out of later history.
- Make requests cancellable and drop responses that arrive after cancellation or after the user moved on.

## 6. Chat interfaces

See [references/chat-ux.md](references/chat-ux.md). Skip it for features without a conversation UI.

## 7. Observe and evaluate

- Log request id, model identifier, prompt version, latency per stage, token usage, finish reason, and outcome. Do not log prompt or response bodies by default.
- Test the harness deterministically with recorded and fault-injected responses.
- Measure quality on the real model with `real-model-evaluation` before launch and after changing model or prompt.

## Done when

The feature handles the example set, each failure mode above has a tested behavior, cost is bounded, and model output cannot exceed the user's permissions.

## Pitfalls

- Pasting the whole database into the prompt and asking the model to count.
- Letting the prompt restate business rules that already exist in code.
- Trusting a model-reported "confirmed" or "success".
- Switching models on the strength of one impressive answer.
