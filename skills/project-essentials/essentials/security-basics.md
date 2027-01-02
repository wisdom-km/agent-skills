# Security basics (M-10)

Mark each item PASS, FAIL, or N/A with a reason. For an offline distributed app ([P-dist] only), items about servers are usually N/A.

1. **Validate on the trusted side.** Client-side checks are for feedback only. For local apps, validate imported files and deep links.
2. **Authorize every request, deny by default.** Check ownership of the specific object, not just that the user is logged in.
3. **No injection.** Parameterized queries; no user input concatenated into shell, paths, or HTML. Confine file access to its directory.
4. **No secrets in clients or the repository.** See [config-and-secrets](config-and-secrets.md).
5. **Cap anything that costs money.** Rate limits and spending limits on model calls, SMS, email, uploads.
6. **Treat model output as untrusted input.** Never pass it straight to eval, SQL, shell, or raw HTML.
7. **Use proven auth and crypto.** Do not write your own. Store tokens in the platform keystore.
8. **Errors reveal nothing internal.** Users get a message and an id.

On long, an OWASP ASVS level 1 self-check is recommended for networked services.
