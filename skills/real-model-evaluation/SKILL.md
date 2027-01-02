---
name: real-model-evaluation
description: "Use to measure how an AI feature performs with a live model: build an eval set, compare models or prompts, check accuracy, regressions, safety, latency, or cost before shipping or switching."
---
# Evaluating live models

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Produce numbers someone else could reproduce and trust. Mocked tests show the harness works; only live runs show how the model behaves.

## Before any paid or external call

Have approval for the provider, the data that may be sent, and a spending limit. Without it, prepare the cases and the plan and stop. Use synthetic or authorized, de-identified data, and isolate real side effects.

## 1. Fix the question and the bar

Write down the decision this informs, the metrics, and the pass criteria before looking at results ([template](templates/EVALUATION_PLAN.md)).

## 2. Build the cases

- Cover common tasks, hard edge cases, inputs that must be refused or escalated, and known past failures ([template](templates/CASES.json)).
- Derive expected outcomes independently of the system under test.
- Split into a development set and a held-out set, keeping paraphrases of one scenario together. Once a held-out case is used for tuning, it is a regression case.
- Twenty to fifty good cases are enough to start. Grow from real failures.

## 3. Choose graders

Prefer, in order: checking final state or exact properties in code; comparison with a reference; a rubric scored by a model; human review. If a model grades, give it a specific rubric, hide which candidate produced the output, randomize order, and check its agreement with human labels on a sample.

Test the grader itself with known-good and known-bad outputs, including empty, malformed, and confidently wrong ones.

## 4. Run fairly

- Same cases, context, tools, and limits for every candidate. Change one factor at a time.
- Reset state between cases. Interleave or randomize order.
- Repeat runs when outputs vary; report the spread.
- Record the model identifier returned by the provider, parameters, prompt version, date, tokens, latency, and cost.
- Multi-turn and agentic tasks: [references/journeys.md](references/journeys.md).

## 5. Report

Follow [references/metrics.md](references/metrics.md) and [templates/EVALUATION_REPORT.md](templates/EVALUATION_REPORT.md). Count every attempted case, including timeouts and errors. Group failures by cause and show examples. State sample size and what the result does not show.

## Stop

Spending limit reached, a safety violation with real effect, or a broken grader or environment. Keep the partial results and mark them partial.

## Done when

Criteria were fixed in advance, the grader was checked, all attempts are accounted for, and the conclusion stays within what was measured.

## Pitfalls

- Tuning on the test set.
- Dropping failed or timed-out runs from the average.
- Declaring a winner from a difference smaller than run-to-run noise.
- Letting one average hide a severe failure in a critical category.
