---
name: architecture-guardrails
description: "Use to enforce architecture rules or team conventions automatically: import boundaries, type constraints, lint rules, structural tests, CI gates, agent hooks, and size or speed budgets."
---
# Guardrails

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Instructions can be ignored; checks run every time. Turn the rules that must hold into checks, and keep that set small.

## Choosing what to enforce

Enforce a rule when breaking it is costly, when it has been broken more than once, or when reviewers keep repeating it. Leave judgment calls and matters of taste to review or drop them.

## Prefer the strongest cheap mechanism

1. **Make it impossible**: types, module visibility, a single API for the operation, separate build targets.
2. **Make it fail to compile or build**: boundary checks in the build graph.
3. **Make CI fail**: lint, structural and contract tests, budget checks.
4. **Stop it locally**: pre-commit and agent hooks. Fast feedback, easy to bypass.
5. **Review**: for what remains. Say so honestly.

## Steps

1. State the rule and why it exists. Reuse the project's existing tools before adding one.
2. Implement the narrowest check that catches real violations.
3. Write the failure message for whoever must fix it: what broke, where, what to do instead, where the rule is documented.
4. Prove it both ways: a deliberate violation fails and a legitimate case passes. Keep both as tests of the check when practical.
5. Wire it into the one local check command and into CI.
6. Record it where the rule is documented. Until it runs in CI, call it "not enforced".

## Adopting in an existing repository

Start in observe mode, which reports without blocking. Look at what it catches, remove false positives, then enforce. Apply it to new or changed code, or record a baseline that may only shrink. Do not demand a repository-wide cleanup first.

Exceptions need a reason, an owner, and an expiry date after which the check fails again.

## Recipes

| Topic | Recipe |
| --- | --- |
| Ready-made `scripts/check`, CI, hooks, branch protection | [mandatory-gates](recipes/mandatory-gates.md) |
| Module and layer boundaries | [dependency-boundaries](recipes/dependency-boundaries.md) |
| Size, speed, and other budgets | [budgets](recipes/budgets.md) |
| Agent hooks and permissions | [hooks](recipes/hooks.md) |
| Logging rules | [logging](recipes/logging.md) |
| Oversized files | [file-size](recipes/file-size.md) |
| Invariants, generated code, doc drift | [invariants](recipes/invariants.md) |

If the project already has a working check command, extend it instead of installing a second one.

## Protect the checks

- Changes to gate definitions, CI, and budget values are high risk and need the owner's agreement. Use code owners or branch rules where available.
- A change may not relax the check that judges it. Propose that separately.
- Keep the required CI job unconditional; some hosts treat a skipped required job as passing.

## Done when

The violation is rejected with an actionable message, valid code passes, the check runs in the normal path, and its documentation says where it is enforced.

## Pitfalls

- Enforcing a rule nobody agreed to.
- Regex checks on source text that break on reformatting. Prefer the AST, types, or behavior.
- So many checks that people stop reading the output. Delete checks that no longer earn their cost.
- Slow checks on every commit. Move heavy ones to a nightly or pre-release run.
