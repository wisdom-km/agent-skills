# Budget checks

Budgets stop gradual bloat. Choosing them is covered in `optimize-speed-and-size`.

## In `scripts/check.conf`

```
SIZE_BUDGETS=dist/app.js:400000 dist/assets:2000000
BUDGET_BUILD_CMD=npm run build
PERF_CMD=node scripts/perf-budget.js
BUDGET_LEVEL=SHOULD
```

- `SIZE_BUDGETS`: `path:max_bytes` pairs for files or directories, measured after `BUDGET_BUILD_CMD`. A missing path fails, so a renamed output cannot pass silently.
- `PERF_CMD`: any command that exits non-zero when a speed, memory, or count budget is exceeded.
- `BUDGET_LEVEL`: `SHOULD` (warn, the default) or `MUST`.

## Setting values

- Measure the current value, then leave modest headroom (often 5-10%).
- For shared CI runners prefer deterministic counts (queries, allocations, bytes, instructions) over wall-clock time. If you must time, compare against the base commit in the same job and take the median.
- Ratchet down after an optimization so the gain is kept.
- Raising a budget is a reviewed decision with a reason, in its own change or called out in the PR.

Print the measured value, the limit, and the largest contributors when failing.
