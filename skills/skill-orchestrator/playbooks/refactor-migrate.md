# Refactor, upgrade, migrate

**Goal:** change structure, platform, or dependency while proving behavior is preserved.

1. **Define "same".** List observable behavior in scope and any differences that are intended.
2. **Capture it.** Characterization tests, golden outputs, or recorded traffic. Include edge and error cases from real usage.
3. **Find every caller** of what moves, including config, scripts, reflection, and serialized data.
4. **Move incrementally.** Add the new path beside the old, switch callers in batches, then delete the old path. Each batch builds and passes.
5. **Compare.** Run old and new on the same inputs and diff. Explain every difference.
6. **Remove the leftovers:** dead code, flags, duplicate dependencies.

## Dependencies and frameworks

Read the changelog and migration guide for each major version crossed. Upgrade one major at a time. Prefer official codemods.

## Data migrations

- Expand, migrate, contract: add the new shape, backfill, switch reads, and only later drop the old.
- Make backfills idempotent and resumable. Batch large tables.
- Old and new application versions may run at the same time; both must work during rollout.
- Back up first and rehearse on a realistic copy. For risky cases use `data-recovery-drill`.

**Judgment:** a big-bang rewrite needs a strong reason. Do not mix feature work into a refactor.

**Done when** equivalence is shown by evidence, intended differences are listed, and the old path is gone or has a dated removal plan.
