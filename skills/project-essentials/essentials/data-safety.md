# Data safety (M-11, R-2)

1. Keep development and production data apart. Agents get development credentials only.
2. Destructive operations need human confirmation. Prefer soft delete or undo.
3. Back up regularly and restore at least once into a separate place. An unrestored backup is a hope.
4. Change schemas through versioned migrations. Test old data to new code. Back up before irreversible migrations.
5. Local apps: data written by the previous version must still load after upgrade.

## Files and packages

- Write atomically: temp file in the same directory, fsync, rename. Never delete the old file first.
- Identify import files by content (magic bytes, manifest), not extension.
- Before restoring, snapshot current state and reject unsupported schema versions and oversized archives.
- Serialize export, snapshot, and restore with writes so copies are consistent. Use the database's backup API.
- Quarantine corrupt files instead of overwriting them.
- Slimming an export touches only the exported copy, never the originals.

## Retention

On tracer and long, note how long data is kept, who can read it, and how a user's deletion request is honored.

To prove recovery under faults, use `data-recovery-drill`.
