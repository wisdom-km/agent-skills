# CLIs, libraries, and scripts

## Command-line tools
- Results to stdout, diagnostics to stderr. Meaningful exit codes. Nonzero on failure.
- `--help` with examples. Support non-interactive use; do not prompt without a TTY.
- Offer `--dry-run` for destructive operations and machine-readable output for scripting.
- Handle Ctrl-C cleanly, large inputs by streaming, and paths portably.

## Libraries
- The public surface is a commitment. Keep it small and documented with a runnable example.
- Follow semantic versioning; avoid breaking changes casually.
- Keep dependencies minimal and ranges reasonable. Do not configure global logging or crash the host process.
- Typed errors callers can branch on.

## Scripts and data jobs
- Rerunnable without duplicating output. Write to a temp location, then publish.
- Validate input schema and fail loudly on surprises. Record row counts in and out.
- Dry runs and explicit targets before touching shared data.
