# New project

**Goal:** the smallest working product that proves the idea, on a base that will not need to be thrown away unless that was the plan.

1. Align on user, problem, first-version scope, and a success example ([alignment](../references/alignment.md)).
2. Use `architecture-from-idea` to choose tier, stack, and structure, and to set size and speed budgets.
3. Set up the G0 basics from `project-essentials`. For a guided user, do this silently.
4. Write only the docs the tier needs (`agent-constraint-docs`).
5. Build one thin end-to-end slice with `vibe-coding-loop` before widening.
6. Once the slice runs, capture how to verify it (`runtime-verification`) and, from tracer up, add CI (`architecture-guardrails`).

**Judgment**

- A weekend script needs steps 1, 5 and a README. Do not produce an architecture binder.
- Get the main path working before adding "professional" extras. Each extra needs a present need.
- Show something running early.

**Done when** the success example works in the running product and the user knows how to start it.
