# Backend services

- Validate input and authorize per object at the edge of every handler.
- Put a timeout and bounded retries on each outbound call. Propagate deadlines.
- Use transactions for multi-step writes; keep remote calls out of them. Use an outbox for events that must accompany a commit.
- Make write endpoints and consumers idempotent.
- Migrations must be compatible with the currently deployed version.
- Paginate and cap query results. Check query plans for new access paths.
- Configuration comes from the environment and is validated at startup.
- Structured logs, health and readiness endpoints, graceful shutdown.
- Guard multi-tenant queries centrally so one missing filter cannot leak data.
- Time-consuming work goes to a queue with status reporting.
