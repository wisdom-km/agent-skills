-- Event inbox. SQLite 3.35+. For PostgreSQL use timestamptz and FOR UPDATE SKIP LOCKED.
-- Times are UTC ISO 8601 text.

CREATE TABLE inbox_events (
  id              INTEGER PRIMARY KEY,
  inbox_id        TEXT NOT NULL,              -- usually one per user
  source          TEXT NOT NULL,
  source_event_id TEXT NOT NULL,
  session_id      TEXT,                       -- set when resuming a session
  status          TEXT NOT NULL DEFAULT 'pending'
                  CHECK (status IN ('pending','running','done','failed')),
  payload         TEXT NOT NULL,              -- untrusted data
  attempts        INTEGER NOT NULL DEFAULT 0,
  run_id          TEXT,
  last_error      TEXT,
  created_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now')),
  updated_at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now')),
  UNIQUE (inbox_id, source, source_event_id)
);
CREATE INDEX inbox_events_pending ON inbox_events (inbox_id, status, created_at);

-- One active worker per inbox. fence increases on every takeover; check it when writing results.
CREATE TABLE inbox_leases (
  inbox_id    TEXT PRIMARY KEY,
  worker_id   TEXT NOT NULL,
  lease_until TEXT NOT NULL,
  fence       INTEGER NOT NULL DEFAULT 1
);

-- Enqueue after authenticating the source:
-- INSERT INTO inbox_events (inbox_id, source, source_event_id, session_id, payload)
-- VALUES (:inbox_id, :source, :source_event_id, :session_id, :payload)
-- ON CONFLICT (inbox_id, source, source_event_id) DO NOTHING;

-- Acquire or renew a lease (no row returned = someone else holds it):
-- INSERT INTO inbox_leases (inbox_id, worker_id, lease_until) VALUES (:inbox_id, :worker_id, :until)
-- ON CONFLICT (inbox_id) DO UPDATE SET
--   fence = CASE WHEN inbox_leases.worker_id = excluded.worker_id THEN fence ELSE fence + 1 END,
--   worker_id = excluded.worker_id, lease_until = excluded.lease_until
-- WHERE inbox_leases.lease_until < :now OR inbox_leases.worker_id = excluded.worker_id
-- RETURNING fence;

-- After taking over, recover abandoned work and park exhausted events:
-- UPDATE inbox_events SET status = 'pending', updated_at = :now WHERE inbox_id = :inbox_id AND status = 'running';
-- UPDATE inbox_events SET status = 'failed', updated_at = :now
--  WHERE inbox_id = :inbox_id AND status = 'pending' AND attempts >= :max_attempts;

-- Claim a batch:
-- UPDATE inbox_events SET status = 'running', attempts = attempts + 1, run_id = :run_id, updated_at = :now
--  WHERE inbox_id = :inbox_id AND status = 'pending'
-- RETURNING id, source, session_id, payload;

-- Finish only while still holding the same fence:
-- UPDATE inbox_events SET status = 'done', updated_at = :now
--  WHERE run_id = :run_id AND status = 'running'
--    AND EXISTS (SELECT 1 FROM inbox_leases WHERE inbox_id = :inbox_id AND fence = :fence);
