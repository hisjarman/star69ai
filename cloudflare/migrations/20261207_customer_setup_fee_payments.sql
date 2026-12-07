-- Customer-initiated $69 setup fee for active accounts without a paid-onboarding row.
-- Additive and idempotent. This does not alter existing customer balances or agreements.
CREATE TABLE IF NOT EXISTS avr_customer_setup_fee_payments (
  payment_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id),
  amount_cents INTEGER NOT NULL CHECK (amount_cents = 6900),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK (currency = 'usd'),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','paid','failed','canceled')),
  paypal_order_id TEXT UNIQUE,
  paypal_capture_id TEXT UNIQUE,
  idempotency_key TEXT NOT NULL UNIQUE,
  failure_reason TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  paid_at TEXT
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_customer_setup_fee_one_pending
  ON avr_customer_setup_fee_payments(customer_id)
  WHERE status = 'pending';

CREATE INDEX IF NOT EXISTS idx_customer_setup_fee_status
  ON avr_customer_setup_fee_payments(status, created_at);
