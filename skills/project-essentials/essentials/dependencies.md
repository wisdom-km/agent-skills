# Dependencies (M-09)

Before adding a dependency:

1. Can the standard library, the platform, or an existing dependency do it?
2. Is it maintained, correctly named, and under a compatible license?
3. What does it add to the shipped artifact? Measure the delta when the project ships a binary or bundle.

Record purpose, license, size delta, and the alternative in the PR.

- Commit the lockfile and install from it in CI (`npm ci`, `pnpm install --frozen-lockfile`, `uv sync --locked`, `cargo --locked`).
- Ecosystems without a default lockfile (Gradle, Maven): pin exact versions, no dynamic ranges, and prefer dependency locking or a version catalog.
- No third-party dependencies: N/A.
- On long, audit before release and enable automated security updates. Triage findings by whether the vulnerable path is reachable.
