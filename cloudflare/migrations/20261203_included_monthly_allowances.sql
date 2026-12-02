-- Separate monthly included minutes from purchased Minute Vault balances.
-- This migration only creates entitlement records; the call allocation/settlement
-- integration remains gated and must be completed before enabling the feature.
CREATE TABLE IF NOT EXISTS avr_included_minute_periods (
  period_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  period_key TEXT NOT NULL,
  starts_at TEXT NOT NULL,
  ends_at TEXT NOT NULL,
  granted_seconds INTEGER NOT NULL CHECK(granted_seconds > 0),
  available_seconds INTEGER NOT NULL CHECK(available_seconds >= 0),
  reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(reserved_seconds >= 0),
  consumed_seconds INTEGER NOT NULL DEFAULT 0 CHECK(consumed_seconds >= 0),
  status TEXT NOT NULL CHECK(status IN ('active','expired','suspended','reversed')),
  idempotency_key TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(available_seconds + reserved_seconds + consumed_seconds <= granted_seconds),
  UNIQUE(customer_id,membership_id,period_key)
);
CREATE INDEX IF NOT EXISTS avr_included_period_customer_active_idx
  ON avr_included_minute_periods(customer_id,status,ends_at);
CREATE TABLE IF NOT EXISTS avr_included_minute_ledger (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  period_key TEXT NOT NULL,
  event_type TEXT NOT NULL CHECK(event_type IN ('monthly_grant','usage_debit','reservation_release','expiry','payment_reversal','admin_adjustment')),
  delta_seconds INTEGER NOT NULL CHECK(delta_seconds <> 0),
  idempotency_key TEXT NOT NULL UNIQUE,
  available_after_seconds INTEGER NOT NULL CHECK(available_after_seconds >= 0),
  reserved_after_seconds INTEGER NOT NULL CHECK(reserved_after_seconds >= 0),
  detail_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_included_ledger_customer_date_idx
  ON avr_included_minute_ledger(customer_id,created_at DESC);
CREATE TRIGGER IF NOT EXISTS avr_included_minute_ledger_no_update
  BEFORE UPDATE ON avr_included_minute_ledger
  BEGIN SELECT RAISE(ABORT,'included-minute ledger is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_included_minute_ledger_no_delete
  BEFORE DELETE ON avr_included_minute_ledger
  BEGIN SELECT RAISE(ABORT,'included-minute ledger is append-only'); END;
