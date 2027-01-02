# Automatic and generated behavior

- **No manual override.** Ship override and "reset to automatic" with the first version of any inference.
- **Override tied to a display name.** Key it to a stable ID and carry it through rename, merge, backup, and migration.
- **Recomputation overwrites user edits.** User edits win.
- **Silent guessing.** Show what was inferred and let users correct cheaply.
- **Unvalidated generated output** goes straight to users or storage. Validate, and fall back to the original or a safe default.
- **Nondeterminism breaks caching and tests.** Record inputs, versions, and outputs.
- **Cost without limit.** Bound calls, tokens, and retries per user action.
- **No path when the model is off.**
