# Concurrency and retries

- **Read, modify, write.** Concurrent updates are lost. Use an atomic update, a transaction, or a version check.
- **Check then insert.** Enforce with a unique constraint.
- **Stale response wins.** An earlier request finishes last. Tag requests and ignore outdated results.
- **Work bound to a screen.** Leaving the screen cancels a save. Run durable work in a longer-lived scope.
- **One global busy flag.** Unrelated features block each other. Track per operation.
- **Retry without idempotency.** A timeout does not mean failure. Carry a request key and query before resending.
- **Retry storms.** Backoff with jitter, a cap, and retries at one layer only.
- **No timeout.** Every remote call needs one, and cancellation should propagate.
- **Message handled twice.** Queues redeliver. Make handlers idempotent.
- **Fire-and-forget.** Errors vanish and work dies with the process. Await, supervise, or queue durably.
- **Lock held across I/O or callbacks.** Deadlocks and stalls. Keep critical sections short and lock ordering fixed.
- **Cleanup skipped on cancellation.** Release resources in a guaranteed cleanup path.
