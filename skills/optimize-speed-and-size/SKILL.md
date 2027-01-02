---
name: optimize-speed-and-size
description: "Use when something is too slow or too large: latency, startup time, memory, CPU, build time, bundle size, installer or binary size, image or export file size. Measure, find the cause, cut it, prove it."
---
# Optimize speed and size

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Make it measurably faster or smaller without changing what it does.

## Pick the mode

- **Targeted**: a specific symptom or budget. Fix the dominant cost and stop when the target is met.
- **Stretch**: the user asks to push hard, or you are doing a planned pass before a major release or after the first full version works. Aim far beyond the obvious, such as 10x or 100x. The aim is to force a different design, not to promise that number.

Do not run a stretch pass in the middle of ordinary feature work. If you notice a likely order-of-magnitude win there, mention it.

## 1. Measure the baseline

- Define the metric and the workload in user terms: cold start to usable, p95 latency, download bytes, size of a typical export.
- Use realistic data and a release build on representative hardware. Debug builds mislead.
- Record the median of several runs, plus the spread. Keep the exact command.
- Capture current outputs so you can prove behavior is unchanged.

## 2. Find where it goes

Break the total into parts and rank them: a profile, a trace, a query plan, or a listing of what is inside the artifact. Work on the largest part. Halving something that is 5% of the total buys almost nothing.

Estimate the floor: the least work or data the job truly needs. The gap between baseline and floor is the room available.

## 3. Cut, biggest lever first

1. **Remove** work or data that nobody needs.
2. **Do it less often**: cache, batch, deduplicate, defer until used.
3. **Do it more cheaply**: better algorithm, index, format, compression.
4. **Do it in parallel or ahead of time.**
5. **Tune** constants and hot loops.

In stretch mode, ask what you would build if the target were mandatory: drop a dependency or runtime, change the data layout, precompute, stream, move work to build time. Try the boldest safe idea early on a narrow prototype.

Levers by area: [speed](references/speed.md), [package size](references/package-size.md), [data and export size](references/data-size.md).

## 4. Keep only measured wins

- One change at a time. Re-measure with the same command.
- Revert anything that does not help beyond noise, however clever.
- Rerun correctness checks after each kept change.
- Stack wins that compose; re-measure the total, since gains rarely add up as expected.

## 5. Stop

Stop when the target is reached in targeted mode. In stretch mode stop when the next ideas are exhausted, gains have flattened, the agreed effort is spent, or going further would cost correctness, compatibility, accessibility, or maintainability the user values. If a further large gain needs such a trade-off, present it as a choice.

## 6. Lock it in and report

Add a budget or regression check near the new value so the gain survives (`architecture-guardrails` `recipes/budgets.md`).

Report before, after, and the ratio, with the workload and environment. Say what was tried and dropped, what the result costs, and how close it is to the floor. Attribute honestly: if the artifact shrank because a platform or feature was dropped, say that.

## Trade-offs that need the user's agreement

Dropping a supported platform or feature, lossy compression of user content, removing data, changing an external format, or adding ongoing cost or a new service.

## Done when

Before and after were measured the same way, behavior is verified unchanged apart from agreed trade-offs, and a check guards the result.

## Pitfalls

- Optimizing by intuition without a profile.
- Measuring with a warm cache after and a cold one before, or on tiny inputs.
- Reporting the best run.
- Trading a smaller download for a much slower start without saying so.
- Claiming 100x from a microbenchmark while the user-visible path barely moved.
