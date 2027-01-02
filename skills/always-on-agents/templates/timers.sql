-- Timers. A scheduler turns due timers into inbox events. Same conventions as inbox.sql.

CREATE TABLE timers (
  id            TEXT PRIMARY KEY,
  inbox_id      TEXT NOT NULL,
  kind          TEXT NOT NULL CHECK (kind IN ('once','recurring')),
  due_at        TEXT NOT NULL,
  recurrence    TEXT,                         -- e.g. cron '0 8 * * *'
  timezone      TEXT,                         -- IANA name
  session_id    TEXT,
  status        TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active','done','cancelled')),
  payload       TEXT NOT NULL,
  created_by    TEXT NOT NULL,
  last_fired_at TEXT,
  CHECK (kind = 'once' OR (recurrence IS NOT NULL AND timezone IS NOT NULL))
);
CREATE INDEX timers_due ON timers (status, due_at);

-- In one transaction per pass:
-- SELECT * FROM timers WHERE status = 'active' AND due_at <= :now;
-- INSERT INTO inbox_events (inbox_id, source, source_event_id, session_id, payload)
-- VALUES (:inbox_id, 'timer', :id || ':' || :due_at, :session_id, :payload)
-- ON CONFLICT (inbox_id, source, source_event_id) DO NOTHING;
-- UPDATE timers SET status = 'done', last_fired_at = :now WHERE id = :id AND kind = 'once';
-- :next_due is the first occurrence after now, computed in the timer's time zone.
-- UPDATE timers SET due_at = :next_due, last_fired_at = :now WHERE id = :id AND kind = 'recurring';
