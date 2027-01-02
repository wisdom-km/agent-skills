---
name: data-recovery-drill
description: "Use to prove backups, restores, or migrations actually work: run a restore drill, inject corruption or interruption on disposable copies, and verify recovered data is complete and consistent."
---
# Data recovery drill

> Gates and red lines: [MANDATORY.md](../project-essentials/MANDATORY.md). Reply in the user's language; write project docs in the project's language.

A backup is proven when restored data has been checked in a working application.

## Safety first

- Inject faults only in an isolated, disposable environment. Confirm the target's identity (path, host, database name, credentials) before each destructive step.
- Disable outbound effects: sync, webhooks, email, payments, scheduled jobs.
- If isolation cannot be shown, stop at a written plan and read-only checks.
- A passed drill does not authorize a restore over production.

## 1. Scope

Decide what is being proven and against which objectives: acceptable data loss (RPO) and recovery time (RTO). Pick the scenarios that match the real risks. A small app may need only a round trip and one corrupted file. See [templates/RECOVERY_TEST_PLAN.md](templates/RECOVERY_TEST_PLAN.md).

## 2. Prepare distinguishable data

Create state A, back it up, then change to state B: edit, add, and delete records and attachments. Keep an unrelated tenant or dataset C that must stay untouched. Write the expected outcome down independently of the backup code ([templates/DATA_ORACLE.md](templates/DATA_ORACLE.md)). Synthetic data in production shape is best; copies of production data need the same protection as production.

## 3. Restore through the real path

Follow the documented procedure, with the documented credentials and keys. Note every undocumented step and manual workaround. Time it.

## 4. Compare

Check content and relationships, not only that files open ([references/compare.md](references/compare.md)). Then use the application: read, write, restart.

## 5. Inject faults

Choose from [references/faults.md](references/faults.md). For each, the result must be one of the allowed outcomes, never a silent mix.

If a supposedly impossible state appears, or C changed, stop and preserve the evidence.

## 6. Clean up and report

Remove drill resources and any copied sensitive data. Report what was tested, how, measured recovery point and time, gaps, and what was not tested ([templates/RECOVERY_REPORT.md](templates/RECOVERY_REPORT.md)). Turn the cheapest valuable check into an automated test.

## Done when

Each scenario in scope has an observed result with evidence, and untested scenarios are listed.

## Pitfalls

- Restoring onto the machine that still has the original files or caches.
- Verifying row counts only.
- Backups that share credentials or storage with production.
- Describing a process kill as a power-loss test.
