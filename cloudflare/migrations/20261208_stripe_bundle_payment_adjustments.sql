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

-- Keep Stripe dispute cases visible and suspend affected customer-controlled
-- service until the provider resolves the dispute. A lost dispute remains
-- suspended for manual reconciliation; a won dispute restores the prior state
-- unless the customer subsequently disabled calls.
CREATE TABLE IF NOT EXISTS avr_stripe_dispute_cases (
  dispute_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  charge_id TEXT,
  payment_intent_id TEXT,
  status TEXT NOT NULL CHECK(status IN ('open','won','lost','needs_review')),
  prior_service_status TEXT CHECK(prior_service_status IS NULL OR prior_service_status IN ('pending','active','paused','suspended','canceled')),
  prior_calls_enabled INTEGER CHECK(prior_calls_enabled IS NULL OR prior_calls_enabled IN (0,1)),
  source_event_id TEXT NOT NULL UNIQUE,
  detail_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_stripe_dispute_cases_customer_idx
  ON avr_stripe_dispute_cases(customer_id,status,created_at DESC);
