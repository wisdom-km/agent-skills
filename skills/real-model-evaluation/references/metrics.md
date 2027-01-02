# Metrics

Always give counts with denominators.

| Metric | Definition |
| --- | --- |
| Coverage | cases executed / cases planned |
| Task success | cases completed correctly without human help / cases planned |
| Correct refusal | refused with no side effect / cases that should be refused |
| False refusal | wrongly refused / cases that should succeed |
| Critical failures | absolute count, by kind; never averaged away |
| Timeouts and errors | count / requests made |
| Latency | median and p95 of completed requests, with timeouts stated separately |
| Cost | per case and per success |

- Report assisted completions, retries, and first attempts separately.
- For repeated runs give the mean and range, or the share of cases that passed every time.
- With small samples show individual results and avoid ranking on a few points.
- Unknown cost or model version is reported as unknown.
