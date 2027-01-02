-- Outbox. Needed for retries, quiet hours, digests, or rate limits. Same conventions as inbox.sql.

CREATE TABLE outbox_messages (
  id         INTEGER PRIMARY KEY,
  inbox_id   TEXT NOT NULL,
  run_id     TEXT NOT NULL,
  kind       TEXT NOT NULL CHECK (kind IN ('message','approval_request')),
  priority   TEXT NOT NULL DEFAULT 'normal' CHECK (priority IN ('urgent','normal','digest')),
  channel    TEXT NOT NULL,
  body       TEXT NOT NULL,
  dedupe_key TEXT NOT NULL,
  status     TEXT NOT NULL DEFAULT 'pending'
             CHECK (status IN ('pending','sending','sent','failed','suppressed')),
  reason     TEXT,
  not_before TEXT,
  attempts   INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now')),
  sent_at    TEXT,
  UNIQUE (inbox_id, dedupe_key)
);
CREATE INDEX outbox_pending ON outbox_messages (status, not_before);

-- Write in the same transaction that finishes the run:
-- INSERT INTO outbox_messages (inbox_id, run_id, kind, channel, body, dedupe_key)
-- VALUES (:inbox_id, :run_id, 'message', :channel, :body, :dedupe_key)
-- ON CONFLICT (inbox_id, dedupe_key) DO NOTHING;

-- Dispatcher claims one message atomically, then sends with dedupe_key as the provider idempotency key:
-- UPDATE outbox_messages SET status = 'sending', attempts = attempts + 1
--  WHERE id = :id AND status = 'pending' RETURNING *;
-- On failure return to 'pending' with a later not_before, or 'failed' after the limit.
