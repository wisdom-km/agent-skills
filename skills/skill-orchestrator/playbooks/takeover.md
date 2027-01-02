# Understand or take over existing code

**Goal:** change an unfamiliar codebase safely without rewriting it to your taste.

1. **Map it.** Entry points, main modules, data stores, external services, how to build, run, and test. Trace one real request or user action end to end.
2. **Run it.** Get the existing build and tests working before editing. Record what was already broken.
3. **Learn the local rules.** Follow the conventions in the code over general preference. Look for ADRs, `AGENTS.md`, and recent history to learn why things are the way they are.
4. **Pin behavior.** Before touching untested code, add characterization tests around what it does today, including oddities someone may depend on.
5. **Change in small steps.** Keep refactors and behavior changes in separate commits.
6. **Introduce standards gradually.** Apply new checks to changed code, in warn-only mode first. Do not reformat the tree or fail the build on old debt.

If the user only asked how something works, stop after step 1 (and 2 if useful) and explain. Cite files.

**Judgment**

- Strange code often encodes a fixed bug. Find out why before removing it.
- Missing G0 items in an inherited project are a backlog, not a blocker, unless the current change depends on them.
- Recommend a rewrite only with evidence that incremental change is more expensive.

**Done when** the requested change works, previously passing tests still pass, and the next person has a short note on how to run things (if none existed).
