-- One Star69AI-funded courtesy pool per customer and paid membership period.
-- The pool is not customer credit, cannot be purchased/transferred, and is never invoiced.
ALTER TABLE avr_minute_reservations ADD COLUMN courtesy_period_key TEXT;
ALTER TABLE avr_minute_reservations ADD COLUMN courtesy_reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(courtesy_reserved_seconds >= 0);

CREATE TABLE IF NOT EXISTS avr_customer_courtesy_periods (
  customer_id TEXT NOT NULL,
  period_key TEXT NOT NULL,
  remaining_seconds INTEGER NOT NULL DEFAULT 300 CHECK(remaining_seconds >= 0),
  reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(reserved_seconds >= 0),
  consumed_seconds INTEGER NOT NULL DEFAULT 0 CHECK(consumed_seconds >= 0),
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  PRIMARY KEY(customer_id, period_key),
  CHECK(reserved_seconds <= remaining_seconds)
);

CREATE INDEX IF NOT EXISTS avr_customer_courtesy_periods_customer_idx
  ON avr_customer_courtesy_periods(customer_id, period_key);
