---
name: architecture-from-idea
description: "Use for a new project or major subsystem to choose an architecture: decide prototype or long-lived, pick a stack, set module boundaries, data ownership, and size and speed budgets."
---
# From idea to architecture

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

Choose the least structure that keeps this project safe to change. Depth follows the tier.

## 1. Understand the drivers

Establish these from context first, then ask only about gaps:

- Who uses it, for what, and what is out of scope.
- The one to three qualities that matter most (speed, reliability, cost, ease of change).
- Expected lifetime and how many people or agents will change it.
- Whether it stores real data ([D]), is distributed ([P-dist]), or is reachable over a network ([P-net]).
- Fixed constraints: platform, existing systems, budget, offline use.
- Rough scale a year out: users, records, file sizes.

With a non-technical user, ask about their situation ("Will it hold things you'd hate to lose?") and make the technical choices yourself.

## 2. Choose the tier

| Tier | Choose when |
| --- | --- |
| demo | It answers one question and will be thrown away. |
| tracer | The thinnest real end-to-end path, kept as the skeleton. The usual default for a new product. |
| long | It will ship to others, live for months, be changed in parallel, or handle money, private data, or migrations. |

Record the choice and one reason. A solo long-lived project is still long, with lighter process.

## 3. Choose the stack

Prefer, in order: what the team or repository already uses; boring, well-documented technology; the option with the smallest shipped footprint that meets the need. One process and one repository until there is a measured reason for more. Name one alternative you rejected and why.

## 4. Set budgets

Pick two to four numbers that users would notice and write them down now, before code exists. Typical: installed or download size, cold start, latency of the main action, size of a typical export, memory. Derive them from comparable products or the platform's norms and mark guesses as provisional. `optimize-speed-and-size` explains how to measure and enforce them. Skip for a demo.

## 5. Shape the structure

**demo**: business rules in plain functions, apart from UI and I/O. Errors printed with context to one place. README says it is a prototype. When finished, record the answer and discard or isolate the code.

**tracer and long**:

1. **Core.** List the business rules. Each rule, count, and category has exactly one implementation, which UI, exports, and model prompts all call.
2. **Dependency direction.** UI calls the core through its public interface. The core knows nothing about UI, frameworks, or storage formats.
3. **Ports at real edges.** Put storage, network, model providers, and clocks behind interfaces when tests need a fake or a replacement is plausible. Do not wrap everything.
4. **Modules by responsibility.** Group what changes together behind a small public surface. Avoid splitting by execution step and avoid catch-all `utils` folders.
5. **One composition root** that wires implementations and holds no business logic.
6. **Data.** Who owns each fact, stable IDs, how the schema evolves, how it is backed up.
7. **Diagnostics.** Decide how a failure will be traced: [LOGGING.md](LOGGING.md).
8. **UI source.** If there is a UI, record where its design comes from: an existing design system, native components, or a Stitch design (`stitch-ui`, only if the user has or wants one).

For the decisions that are expensive to reverse, sketch two options before choosing. Prototype the riskiest technical unknown early.

On long, go further with [references/long-lived.md](references/long-lived.md).

## 6. Close the product loops

Answer whichever apply, in a line each:

- If something is inferred automatically, where does the user override it and return to automatic, and does the override survive renames and backups?
- If automation or the network is down, can the core task still be done?
- Which drafts and filters must survive leaving the screen?
- What happens at a hundred times the demo data?

## 7. Write it down and hand off

Record decisions where the next session will find them (`agent-constraint-docs`). On long, mark each hard rule as machine-checked (`architecture-guardrails`) or reviewed. Then clear G0 and build the first slice with `vibe-coding-loop`; later features will copy it, so make it representative.

## Done when

Tier, stack, budgets, module boundaries, and data ownership are decided and recorded at the depth the tier needs, and the first slice can start.

## Pitfalls

- Building empty modules, plugin systems, or services for features nobody has approved. Keep seams; skip empty rooms.
- Letting a demo drift into production. Upgrading a tier means revisiting steps 3-7 and rerunning G0.
- Copying a large company's architecture into a small project.
- Inventing performance numbers. Mark them provisional until measured.
- Adding "professional" features before the main path works end to end.
