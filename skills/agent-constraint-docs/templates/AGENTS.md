# AGENTS.md

<One sentence: what this is and for whom.> Not in scope: <...>.

## Commands

| Task | Command |
| --- | --- |
| Install | `<...>` |
| Run | `<...>` |
| One test | `<...>` |
| Full check | `scripts/check` |
| Logs | `<...>` |

## Mandatory items

- Tier: <demo|tracer|long>. Real data: <yes|no>. Distributed: <yes|no>. Networked: <yes|no>.
- Never: commit or log secrets; irreversibly change real data without a backup; report a check that did not run.
- Full check: `scripts/check`. Also required: <manual items for this project>.
- Waivers: `docs/WAIVERS.md`, in the owner's words.
- While a required item is unmet, the work is not done.

## Where to look

| Task | Read |
| --- | --- |
| Change business rules | `docs/ARCHITECTURE.md` |
| Verify a user flow | `<verification skill or doc>` |
| <Only if used> Build a screen from a Stitch design | the `stitch-ui` skill |

## Project rules

- <Rule>. <Reason>. <How it is enforced>.

## Traps

- <Generated files, surprising behavior, patterns not to copy>.

## Ask first

Changing gates, public contracts, or stored data; adding paid services; releasing.
