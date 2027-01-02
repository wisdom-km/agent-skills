# Pitfalls

Traps that repeatedly survive code review and tests. Open only the files whose trigger matches the change at hand. Projects can keep their own list in the same form, tied to their paths.

| If the change touches | Read |
| --- | --- |
| Saved files, databases, schemas, caches, import or export | [data](data.md) |
| Async work, retries, queues, locks, cancellation | [concurrency](concurrency.md) |
| Dates, money, units, text encoding, identifiers | [values](values.md) |
| Screens, forms, lists, navigation | [ui](ui.md) |
| Auth, permissions, user input, files from outside, secrets | [security](security.md) |
| Build config, packaging, dependencies, CI, release | [build-release](build-release.md) |
| Tests, fixtures, mocks, evaluation | [testing](testing.md) |
| Automatic classification, recommendations, generated content | [automation](automation.md) |

Each entry: the trap, then what to do instead.
