# Other invariants worth encoding

- **Single write path**: only one module may write to a store; enforce with visibility or import rules.
- **Atomic updates**: a test fires concurrent requests and checks the result.
- **Idempotency and round trips**: property tests.
- **Generated files**: regenerate in CI and fail on any diff.
- **Doc drift**: check that paths, commands, and symbols named in docs exist.
- **Schema compatibility**: compare against the released schema and reject breaking changes.
- **Applied migrations**: reject edits to migration files that already shipped.
- **Version sync**: every manifest carries the same version.
- **Diff-triggered checks**: map risky paths to the extra tests or review they require, so only relevant checks run.
