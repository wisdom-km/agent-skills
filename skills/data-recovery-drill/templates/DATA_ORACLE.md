# Expected states

| Item | A (backed up) | B (after changes) | Expected after restoring A |
| --- | --- | --- | --- |
| record 1 | v1 | v2 | v1 |
| record 2 | present | deleted | present |
| record 3 | absent | present | absent |
| attachment | hash X | hash Y | hash X |
| dataset C | unchanged | unchanged | unchanged |
