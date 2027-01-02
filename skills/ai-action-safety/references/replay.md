# Retries, unknown outcomes, and undo

| Case | Behavior |
| --- | --- |
| Same key, same parameters | Return the stored result |
| Same key, different parameters | Reject |
| New key, similar content | A separate operation; optionally warn about a likely duplicate |
| Sent, response lost | Status unknown. Query the outcome; do not resend until known |

- Enforce key uniqueness in storage, scoped to actor and operation. Write the key and the change atomically.
- For external services, record the intent durably before calling, pass a stable idempotency key, and reconcile. If the service supports neither lookup nor deduplication, hand unknown outcomes to a person.
- Undo is a new, idempotent action linked to the original. Check whether later edits touched the same data and surface conflicts instead of overwriting them.
- Where an audit trail matters, correct with a compensating entry.
