# Parallel work and handoff

## Parallelize only when it pays

Good fits: independent modules, broad searches, competing attempts at a hard problem, review. Poor fits: tightly coupled edits, small tasks, anything sharing mutable state.

1. Settle shared interfaces and file ownership first.
2. Give each worker its own worktree or disjoint set of files.
3. Write a self-contained brief: goal, relevant paths, constraints, what done means, how to verify, what to return.
4. Ask for a compact result: what changed, evidence, open issues.
5. Integrate one result at a time and run the full check on the combination. Passing separately is not passing together.
6. You own the outcome. Inspect the work rather than trusting the summary.

Cap concurrency at what you can review. Clean up worktrees and branches you created.

## Handoff

Before a long pause, a context reset, or passing to another agent or person, leave a note:

```
Goal:
Done (with commits):
In progress / next step:
Decisions and why:
How to verify:
Known problems and blockers:
Do not touch:
```

Keep it short and factual. The receiver verifies the state (git log, tests) before trusting the note. Store it where the project keeps plans, and delete or archive it when the work is finished.
