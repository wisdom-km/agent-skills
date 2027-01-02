# Errors (M-05)

- Do not swallow errors. An intentionally ignored error gets a comment saying why.
- Handle an error where a decision can be made; log it once with context.
- Users see a plain message, what to do next, and an error id. Stack traces and internals stay in logs.
- The error id shown to the user must be findable in the logs. Test that path end to end.
- Fail closed on auth, payment, and validation errors.
- Add a global handler for uncaught errors and unhandled rejections.
- Distinguish expected failures (bad input, offline) from bugs. Retry only idempotent operations, with backoff and a limit.

Log format, retention, and size caps: `debug-with-logs` `LOGS.md`.
