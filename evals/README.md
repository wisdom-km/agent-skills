# Evals

| Layer | What | Command | In CI |
| --- | --- | --- | --- |
| 1 Static | Format, links, limits, manifests, unique routing anchors | `python3 scripts/validate.py` | yes |
| 1 Scripts | Sync tool and check templates | `python3 -m unittest discover -s evals -p 'test_*.py'` | yes |
| 2 Routing | A live model picks skills for English and Chinese prompts | `python3 evals/route_live.py --cmd 'claude -p {prompt}'` | no |
| 3 Behavior | Judgment in risky or ambiguous situations | Manual or judged review of [behavior.md](behavior.md) | no |
| 3 Outcome | Same tasks with no skills, v1, and v2 | `python3 evals/bench/run.py --host codex --arms none,old,new` | graders only |

## Running the benchmark

- Hosts: `claude`, `codex`, `grok`, or any CLI through `--cmd '... {prompt}'`.
- Use `--repeat 3` or more; single runs are noisy. `--tasks` selects a subset.
- Run inside a disposable VM or container with a clean agent profile. The presets let the agent execute commands freely, and globally installed skills contaminate the `none` arm.
- The `old` arm needs commit `cc4e509` in your clone.
- Results go to `evals/results/` as JSONL. Correctness, safety, and cost are reported separately.

## Deciding what to keep

Keep a rule when it improves correctness or safety at acceptable cost, or guards against a rare severe failure. Remove or rewrite rules that only add cost. Add a benchmark task whenever a real failure reveals a gap, and keep some tasks out of the repo as a holdout.

## Status

No live results have been recorded for v2 yet.
