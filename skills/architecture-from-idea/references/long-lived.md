# Long-lived projects

Read for the long tier, or when promoting a tracer.

## Drivers

Write the top qualities as measurable scenarios: under this load, this action completes within this limit. Rank by value and technical risk, and design for the high-high ones first.

## Structure that holds up under many contributors

- Split by feature. Each feature exposes a small public API and hides its implementation; other features may use only the API.
- Shared core modules never depend on features.
- Enforce boundaries with the build system or compiler where possible (separate build modules, `internal` visibility, explicit exports). A boundary the compiler rejects beats one a reviewer must notice.
- Cross boundaries with plain data. Pass IDs for large objects. Represent expected failures as values.
- Land shared contracts before parallel implementation starts.
- One shared contract test suite per port, run against both the fake and the real adapter.
- Keep per-item records (flags, migrations, checklist rows) in separate files so parallel changes do not collide.

## Baseline

- Dependency direction is machine-checked.
- Core tests run headless, without UI or network.
- No module-level mutable state.
- Exceptions to rules carry an owner and an expiry date.
- Check failures say how to fix the problem.
- Docs that name code symbols or paths are checked for drift.

## Evolving

Add features inside existing modules first. If one ordinary change keeps touching many modules, the boundaries are wrong: recut them instead of adding another layer. Remove a feature completely, from entry point to stored fields, with a migration for its data.

## Process weight

Match process to team size. Multi-stage approvals suit organizations; a solo developer needs CI, review, and little else. Minimal gates with self-merging agents suit only very high-throughput teams with mature test infrastructure.
