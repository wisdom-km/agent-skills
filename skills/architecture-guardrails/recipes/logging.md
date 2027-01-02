# Logging checks

| Rule | Check |
| --- | --- |
| No bare printing in core | `no-console`, Ruff `T20`, or `CORE_DIRS` in `check.conf` |
| Structured calls | Ban string concatenation or interpolation in log calls |
| No secrets in logs | Custom lint on sensitive field names; scan captured test logs for planted canary secrets |
| Required fields present | Capture logs in a test and assert fields |
| Failures are traceable | Force an error in a test; assert exactly one ERROR with the correlation id and cause |
| Logging cannot crash the app | Make the sink throw or fill up in a test |

Assert on event names and fields, never on message wording. Whether context is sufficient remains a review question.
