-- Idempotent Stripe refund/dispute adjustment evidence for purchased minute bundles.
-- Refunds reverse only the proportional paid minute entitlement. Disputes hold the
-- remaining purchased minutes until Stripe reports a won/lost resolution.
CREATE TABLE IF NOT EXISTS avr_minute_bundle_payment_adjustments (
  adjustment_id TEXT PRIMARY KEY,
  purchase_id TEXT NOT NULL REFERENCES avr_minute_bundle_purchases(purchase_id) ON DELETE RESTRICT,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  adjustment_type TEXT NOT NULL CHECK(adjustment_type IN ('refund','dispute_opened','dispute_won','dispute_lost')),
  external_reference TEXT NOT NULL,
  source_event_id TEXT NOT NULL UNIQUE,
  amount_cents INTEGER NOT NULL CHECK(amount_cents >= 0),
  reversed_seconds INTEGER NOT NULL CHECK(reversed_seconds >= 0),
  idempotency_key TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL CHECK(status IN ('applied','open','resolved')),
  detail_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_minute_bundle_adjustments_purchase_idx
  ON avr_minute_bundle_payment_adjustments(purchase_id,adjustment_type,created_at);
CREATE INDEX IF NOT EXISTS avr_minute_bundle_adjustments_customer_idx
  ON avr_minute_bundle_payment_adjustments(customer_id,created_at DESC);
