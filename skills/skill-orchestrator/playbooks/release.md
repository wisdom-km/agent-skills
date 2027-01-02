# Release

1. Confirm scope and version with the user if not already given.
2. Run the pre-release half of G3 (`project-essentials`, `essentials/release.md`) on the exact commit.
3. Exercise the main flows in the built artifact (`runtime-verification`).
4. Check artifact size against its budget. Before a major release, consider an `optimize-speed-and-size` pass.
5. Review pending migrations and feature flags; confirm the rollback path.
6. Get approval, then publish using the project's normal pipeline.
7. Run post-release checks: tag, artifact digest, smoke test, error rates.

If anything fails after publishing, roll back first and investigate second.

**Done when** users can get the new version, it was verified after publishing, and the result is reported with any untested platforms named.
