# Speed and memory levers

**Measure with** the platform profiler (perf, py-spy, Chrome DevTools, Instruments, Android Studio profiler, pprof), `EXPLAIN ANALYZE`, and timestamps around stages.

## Usual large wins

- N+1 queries or calls: batch, join, or prefetch.
- Missing or unusable index; filtering in the application instead of the database.
- Quadratic loops from membership tests on lists or repeated scans.
- Recomputing the same result: memoize or precompute, with a clear invalidation rule.
- Work at startup that can wait until first use.
- Sequential awaits for independent I/O.
- Chatty rendering: repeated layout, whole-tree updates, unvirtualized lists.
- Blocking the UI or event-loop thread.
- Per-item overhead: system calls, allocations, log lines, process launches.

## Memory

Stream instead of loading whole files. Bound caches and queues. Check for leaked listeners and retained references with two heap snapshots.

## Model calls

Avoid the call when code can answer. Trim context, cache stable prefixes, use a smaller model for easy steps, stream output, run independent calls together.

## Builds and tests

Cache dependencies and outputs, split slow suites, run only affected targets, parallelize.
