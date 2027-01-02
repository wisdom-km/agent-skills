# Config and secrets (M-03, R-1)

The test: the repository could be made public right now without leaking a credential.

1. Read secrets from the environment or a secret store. Ignore `.env` before creating it.
2. Commit a [.env.example](../templates/.env.example) with names and placeholders. N/A if the project has no configuration.
3. Fail fast at startup when required configuration is missing, naming the variable.
4. Anything shipped to a client (web bundle, extension, mobile or desktop binary) is public. Keep private keys on a server.
5. If the user pastes a secret into chat, do not write it into source. Wire up an environment variable and suggest rotating it.

## If a secret was committed

1. Rotate or revoke it first. Deleting the file later leaves it in history.
2. `git rm --cached` the file and ignore it.
3. Clean history only with the owner's approval; it rewrites shared commits.

From tracer up, scan for secrets before commit or in CI. On long, enable push protection on the host.
