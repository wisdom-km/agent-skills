# Memory design

- **Storage and per-user isolation:**
- **Loaded on every run (keep small):**
- **Loaded on demand:**
- **Retention, pruning, user access and deletion:**

| Kind | Example | Written by | Expiry |
| --- | --- | --- | --- |
| Standing instructions | "Never contact clients on weekends" | Authenticated user only | Until changed |
| Notes and preferences | | Agent, with source and date | Review periodically |
| Already reported | item key, time | Outbox | Rolling window |
| Task progress | goal, done, next step, blockers | Agent | Archive when closed |
