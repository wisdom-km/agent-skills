# Build and release

- **Stale artifact.** The build passed but packaged old output. Declare all inputs to incremental tasks and inspect the artifact.
- **Works only in debug or on the dev machine.** Run the release build from a clean checkout. Watch for minification, tree shaking, and case-sensitive paths.
- **Missing files in the package.** Install the built package in an empty project.
- **Version drift** between manifests, tags, and the running app. Derive from one place.
- **Tests pinned to the current version or date.**
- **Only part of the suite runs in CI.** Confirm each shipped module is built and tested.
- **Cache keys in CI** that hide a broken clean build.
- **Upgrade path untested.** Install over the previous release with existing data.
- **Signing keys** unmanaged, or debug keys used for distribution.
- **Rollback ignores migrated data.**
- **New dependency** added for a trivial need, unpinned, or with an incompatible license.
