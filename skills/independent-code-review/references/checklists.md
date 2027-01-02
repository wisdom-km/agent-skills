# Diff-triggered checklists

Apply only the sections the diff touches.

**Stored data or schema.** Backward compatible with deployed code and old clients? Migration reversible or backed up? Existing rows handled? Writes atomic?

**Auth and permissions.** Checked on the server for this specific object? Denied by default? Tenant isolation?

**Untrusted input.** Injection into queries, shell, paths, templates, HTML? Size limits? Deserialization and archive extraction safe? Server-side fetches restricted?

**Secrets and personal data.** In code, logs, errors, URLs, analytics, or client bundles?

**Concurrency and retries.** Check-then-act races? Idempotent handlers? Timeouts and bounded retries? Stale responses overwriting newer state?

**Money and quantities.** Exact arithmetic, rounding, units and currency, overflow? Computed independently of the client?

**Public API or file format.** Breaking changes? Versioning? Unknown fields?

**UI.** Loading, empty, and error states? Double submission? Keyboard and screen reader? Late responses after navigation?

**External calls and cost.** Timeouts, failure handling, pagination, spend caps?

**Performance.** Work inside loops, unbounded queries or memory, heavy startup work, large new assets?

**Model output.** Validated before use? Can injected content trigger actions? Worst case bounded?

**Build, CI, dependencies.** Lockfile consistent? New dependency justified and pinned? Workflow permissions minimal? Untrusted PR code with secrets?

**Time.** Zones, daylight saving, month ends, monotonic clocks for durations?

**Deletion.** All references, jobs, configs, and docs removed? Data left behind on purpose?
