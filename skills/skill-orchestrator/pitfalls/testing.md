# Tests and evidence

- **Testing the mock.** The mock encodes the assumption that is wrong. Add a contract test against the real thing.
- **Synthetic fixtures only.** Capture real, scrubbed samples, including old data.
- **Asserting counts or existence.** Assert content.
- **Asserting on source text** instead of behavior.
- **Never saw it fail.** Break the code once to confirm the test notices.
- **Only the happy path changed.** Also assert what must stay unchanged.
- **Shared state between tests,** order dependence, real clocks, real network.
- **Expected values produced by the code under test.**
- **Evidence from a different commit, build, or device** than the one being shipped.
- **Tuning to the visible examples.** Hold some back.
- **Weakened assertion** committed alongside the fix.
