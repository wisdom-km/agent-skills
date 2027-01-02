# Data and storage

- **Overwrite in place.** A crash leaves half a file. Write a temporary file beside it, flush, and atomically replace. Copying over the target or deleting it first is not atomic.
- **Read failure treated as empty.** The next save wipes real data. Distinguish missing from unreadable; move unreadable data aside under a unique name.
- **Side files forgotten.** A new settings or attachment file is left out of backup, restore, rename, and account deletion. Update all of them together.
- **Backup taken mid-write.** Use the database backup API or the same lock as writers for every export path.
- **Restore trusts its input.** Validate format, version, size, and paths before touching current data; keep a snapshot to return to.
- **Format detected by file extension.** Check the content.
- **Destructive migration for tidiness.** Prefer additive changes; old app versions may still open the data.
- **Cache key misses an input.** Include every parameter and the version of the code or schema that produced the value. Do not cache transient failures.
- **Derived or positional IDs persisted.** Reordering or reprocessing shifts them. Store stable IDs.
- **Two sources of truth.** The same total computed in two places drifts. Compute once.
- **Unbounded growth.** Logs, history, caches, and temp files need limits.
- **Check constraints only in app code.** Put uniqueness and references in the schema.
