# Release (M-13)

## Pre-release

- Tests pass on the exact commit being released (M-06).
- Version follows semver and matches in every manifest. The changelog describes user-visible changes.
- Rollback steps are written. Separate rolling back code from rolling back data.
- The artifact is built from that commit. Confirm the expected change is actually inside it; stale caches ship old code under a new version.
- Run the release artifact once. For apps with stored data, upgrade over the previous version using test data.
- Signing identity is settled before the first public distribution, including who can recover the key.
- Note size changes with their cause (architectures, assets, compression).

## Publish

Only with the user's authorization.

## Post-release

- The tag points at the tested commit.
- Download what users will get and compare its digest with the verified artifact.
- Record which platforms were run and which were not.
