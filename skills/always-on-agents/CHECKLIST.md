# Always-on agent checklist

Skip what the design deliberately omits, and say so.

**Inbox**
- [ ] The same event delivered twice causes one effect.
- [ ] Unauthenticated events are rejected.
- [ ] Killing a worker mid-run leads to a retry without repeating side effects.
- [ ] An event that always fails is parked after the limit and raises an alert.
- [ ] Two workers cannot process one inbox at once.

**Timers**
- [ ] A repeated scheduler pass enqueues one event.
- [ ] Recurring times hold in the user's time zone across daylight saving.
- [ ] Downtime produces one catch-up event.
- [ ] Users can list and cancel timers.

**Memory**
- [ ] A new run with only stored memory can continue an open task.
- [ ] Memory is per user, bounded or pruned, backed up, and free of secrets.
- [ ] Instructions injected through event content are not saved as user instructions.

**Permissions**
- [ ] Every tool has a policy; unlisted tools are denied.
- [ ] Allowed-by-default actions were approved by the owner.
- [ ] Deferred actions resume correctly, expire safely, and recheck state.
- [ ] Credentials are not readable from the agent's context.

**Outbox**
- [ ] A no-change run sends nothing.
- [ ] The same news is not sent twice.
- [ ] Quiet hours, caps, and user opt-out work.

**Operations**
- [ ] Per-run and per-day limits are enforced.
- [ ] The pause switch stops new runs and pending sends.
- [ ] Missed runs and failures raise alerts.
