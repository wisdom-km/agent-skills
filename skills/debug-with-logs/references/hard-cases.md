# Hard cases

| Symptom | Likely causes | Try |
| --- | --- | --- |
| Intermittent failure | Race, ordering, shared state, time, randomness | Run in a loop with more concurrency; record ordering; fix seeds and clocks |
| Works locally only | Versions, env vars, locale, timezone, file case, cached build | Diff environments; build clean in a container |
| Fails only with real data | Shape, encoding, size, old schema | Copy the failing record (scrubbed) into a fixture |
| Stale result | Cache key misses an input or version; two sources of truth | Bypass the cache; list every input the key should include |
| Memory grows | Unbounded cache, listeners, global lists | Compare two heap snapshots |
| Hang or timeout | Deadlock, missing timeout, pool exhaustion, retry storm | Dump stacks; check what each side waits on |
| Duplicate effect | Retry without idempotency, double submit, redelivery | Trace one logical operation across attempts |
| Slow after a change | N+1 queries, missing index, lost cache, sync I/O | Measure first; see `optimize-speed-and-size` |
| Only on one device | OS version, permissions, vendor restrictions, locale | Get logs from that device; check platform notes |
| Passes in tests, fails in app | Mocks hide the real behavior; different config | Run against the real dependency |
| Corrupted file after crash | Non-atomic write, interleaved writers | Inspect the bytes; look for partial writes |

When several rounds of fixes each move the problem somewhere else, suspect the model underneath: unstable identifiers, shared mutable state, or two owners of one fact.
