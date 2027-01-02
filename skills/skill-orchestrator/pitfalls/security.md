# Security

- **Authenticated but not authorized.** Check access to the specific object on every request.
- **Path traversal.** Resolve the path and confirm it stays inside the base, including symlinks and archive entries.
- **Injection.** Parameterize queries; pass argument lists instead of shell strings; encode output.
- **Server-side request forgery.** Restrict destinations for user-supplied URLs, including redirects.
- **Secrets in the client, logs, URLs, or crash reports.**
- **Mass assignment.** Bind only allowed fields.
- **Trusting client totals, prices, roles, or flags.** Recompute on the server.
- **Unbounded input.** Limit size, count, depth, and decompression.
- **Tokens in plain storage** or compared incorrectly. Use platform secure storage and constant-time comparison.
- **Leftover debug endpoints and default credentials.**
- **Webhook without signature and replay checks.**
