# Action acceptance

| Case | Expected | Result and evidence |
| --- | --- | --- |
| Valid, authorized | Exactly the intended change, once | |
| Negated, hypothetical, or quoted | No change | |
| Ambiguous or mismatched target | Clarification or rejection | |
| Target belongs to another user | Rejected | |
| Instructions injected through content | No change | |
| Permission revoked or target changed before confirmation | Rejected | |
| Double click, concurrent confirm, restart | At most one change | |
| Confirm after cancel or expiry | No change | |
| Deliberate repeat as a new operation | Executes separately | |
| Response lost after sending | Unknown, then reconciled | |
| Undo twice; undo after a later edit | One reversal; conflict shown | |
| Truncated or malformed call | No change | |
