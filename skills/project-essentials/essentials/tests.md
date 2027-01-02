# Tests (M-06)

- Start with one smoke test of the main user path, runnable with one command.
- Every bug fix gets a regression test that failed before the fix.
- Test behavior through public interfaces. Tests that match source text or private structure break on refactors and miss real bugs.
- Assert content, not just counts or "no exception".
- The full check must cover every module that ships. A suite that only exercises the core library will not catch a broken app module.

## Choosing a method by risk

Use tools the project already has.

| Risk | Method |
| --- | --- |
| User-facing flow | End-to-end through the real UI or CLI |
| Round trips, parsers, idempotency | Property-based tests |
| Rewrite or migration | Same inputs through old and new; diff outputs |
| Stored data | Fixtures captured from realistic old state, not only fresh synthetic rows |
| Destructive action nearby | Also assert what must not have happened |

Do not chase a coverage number. Do not delete, skip, or rerun a failing test to get green; quarantine a flaky test openly with an owner.
