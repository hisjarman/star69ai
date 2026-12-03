-- Customer-initiated account lifecycle requests. This queue records cancellation/deletion
-- intent without deleting legally retained financial evidence or orphaning provider resources.
CREATE TABLE IF NOT EXISTS avr_account_lifecycle_requests (
  request_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  clerk_user_id TEXT NOT NULL,
  request_type TEXT NOT NULL CHECK(request_type IN ('membership_cancel','account_deletion')),
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','processing','completed','rejected','needs_review')),
  requested_email TEXT NOT NULL,
  provider_action_json TEXT NOT NULL DEFAULT '{}',
  retention_notice TEXT,
  fulfillment_evidence TEXT,
  idempotency_key TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  completed_at TEXT
);
CREATE INDEX IF NOT EXISTS avr_account_lifecycle_customer_idx
  ON avr_account_lifecycle_requests(customer_id,created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS avr_account_lifecycle_one_open_request_idx
  ON avr_account_lifecycle_requests(customer_id,request_type)
  WHERE status IN ('pending','processing','needs_review');
