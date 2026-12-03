-- Link PayPal six-/twelve-month prepaid purchases to the customer-controlled
-- membership and included-minute ledger without inventing Stripe subscription IDs.
-- Membership rows remain status='pending' in the Stripe-shaped table; this table
-- is the authoritative active prepaid entitlement and payment reference.
CREATE TABLE IF NOT EXISTS avr_prepaid_membership_terms (
  term_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL UNIQUE REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  payment_provider TEXT NOT NULL CHECK(payment_provider='paypal'),
  paypal_order_id TEXT NOT NULL UNIQUE,
  paypal_capture_id TEXT NOT NULL UNIQUE,
  amount_cents INTEGER NOT NULL CHECK(amount_cents IN (49500,99000)),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  prepaid_months INTEGER NOT NULL CHECK(prepaid_months IN (6,12)),
  starts_at TEXT NOT NULL,
  ends_at TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','expired','refunded','disputed','canceled')),
  idempotency_key TEXT NOT NULL UNIQUE,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(ends_at > starts_at)
);
CREATE INDEX IF NOT EXISTS avr_prepaid_membership_terms_customer_status_idx
  ON avr_prepaid_membership_terms(customer_id,status,ends_at);
