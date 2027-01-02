# Fault scenarios

| Scenario | Expected |
| --- | --- |
| Truncated, bit-flipped, or wrong-format backup | Rejected before current data is touched |
| Missing attachment or missing encryption key | Clear error; current data intact |
| Backup from a newer schema | Rejected with an explanation |
| Backup from each supported older schema | Restored and migrated |
| Interrupted before the commit point | Old state, or a resumable restore |
| Interrupted after the commit point | New state, exactly once |
| Storage full during restore or rollback | No loss of the last good copy |
| Writes arriving during backup | A consistent snapshot |
| Same restore run twice | Same result, no duplicates |

Hit interruption points deterministically with a hook, breakpoint, or injected error rather than a guessed sleep. Use a size-limited volume or quota for storage exhaustion, never the host disk. Name the method used: simulated error, process kill, VM stop, or physical power cut.
