# Five checks

Habits borrowed in spirit from [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills). This is not affiliated with that project.

| Check | Where it lives now |
| --- | --- |
| Common excuses | The "Pitfalls" section of each skill, limited to traps specific to that skill |
| Red flags | Red lines R-1 to R-3 in `skill-orchestrator` and [MANDATORY.md](../skills/project-essentials/MANDATORY.md); skill-specific stop conditions in each skill |
| Travel light | `SKILL.md` holds decisions and the definition of done; detail sits in reference files |
| Routing quiz | `evals/routing.json` in the repository, checked by `scripts/validate.py` |
| Three reviewers | Correctness, safety, and "is the architecture intact?" before merging, in `independent-code-review` |

`stitch-ui` is frozen and still uses the original layout: an excuse table and five stop lines at the top. Read the left column as the temptation and do what the right column says. Its first three stop lines are R-1, R-2, and R-3.

## Using them

- An excuse is answered by doing the thing, not by acknowledging it.
- On a red flag, stop and take the listed action. Red lines cannot be waived.
- The three review questions are part of review (M-07), not extra gate IDs. The architecture question asks whether the change respects the existing design; designing the system belongs to `architecture-from-idea`.

## Limits

A passing static routing check only shows that descriptions do not share anchors. Whether agents pick the right skill, and whether hooks and gates hold in live sessions, needs real runs ([issue #8](https://github.com/wisdom-km/agent-skills/issues/8)).
