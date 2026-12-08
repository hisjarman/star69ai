-- Provider-neutral billing foundation for the PayPal migration.
-- Additive only: existing Stripe IDs, memberships, invoices, balances and webhook rows are untouched.
-- Do not apply to production until the migration has been reviewed and a D1 backup is captured.

CREATE TABLE IF NOT EXISTS avr_billing_consents (
  consent_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  provider TEXT NOT NULL CHECK(provider IN ('paypal','stripe')),
  consent_type TEXT NOT NULL CHECK(consent_type IN ('recurring_membership','unscheduled_topup','recurring_and_topup')),
  terms_version TEXT NOT NULL,
  terms_sha256 TEXT NOT NULL CHECK(length(terms_sha256)=64),
  catalog_key TEXT,
  recurring_amount_cents INTEGER CHECK(recurring_amount_cents IS NULL OR recurring_amount_cents>0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  interval_unit TEXT CHECK(interval_unit IS NULL OR interval_unit IN ('day','week','month','year')),
  interval_count INTEGER CHECK(interval_count IS NULL OR interval_count>0),
  setup_fee_cents INTEGER NOT NULL DEFAULT 0 CHECK(setup_fee_cents>=0),
  topup_monthly_cap_cents INTEGER NOT NULL DEFAULT 0 CHECK(topup_monthly_cap_cents>=0),
  acceptance_source TEXT NOT NULL,
  accepted_at TEXT NOT NULL,
  actor_user_id TEXT,
  ip_sha256 TEXT,
  user_agent_sha256 TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(consent_type NOT IN ('recurring_membership','recurring_and_topup') OR
        (catalog_key IS NOT NULL AND recurring_amount_cents IS NOT NULL AND interval_unit IS NOT NULL AND interval_count IS NOT NULL)),
  CHECK(consent_type!='recurring_and_topup' OR topup_monthly_cap_cents>0),
  CHECK(consent_type!='unscheduled_topup' OR topup_monthly_cap_cents>0)
);

CREATE INDEX IF NOT EXISTS idx_billing_consents_customer
  ON avr_billing_consents(customer_id,accepted_at DESC);

CREATE TRIGGER IF NOT EXISTS avr_billing_consents_no_update
 BEFORE UPDATE ON avr_billing_consents
 BEGIN SELECT RAISE(ABORT,'billing consent evidence is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_billing_consents_no_delete
 BEFORE DELETE ON avr_billing_consents
 BEGIN SELECT RAISE(ABORT,'billing consent evidence is append-only'); END;

CREATE TABLE IF NOT EXISTS avr_billing_payment_methods (
  payment_method_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  provider TEXT NOT NULL CHECK(provider IN ('paypal','stripe')),
  provider_customer_id TEXT,
  provider_token_ciphertext TEXT NOT NULL,
  provider_token_fingerprint TEXT NOT NULL,
  source_type TEXT NOT NULL CHECK(source_type IN ('paypal','card','venmo','other')),
  status TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','revoked','expired','needs_update')),
  is_default INTEGER NOT NULL DEFAULT 0 CHECK(is_default IN (0,1)),
  display_brand TEXT,
  last_four TEXT CHECK(last_four IS NULL OR (length(last_four)=4 AND last_four GLOB '[0-9][0-9][0-9][0-9]')),
  expiry_month INTEGER CHECK(expiry_month IS NULL OR expiry_month BETWEEN 1 AND 12),
  expiry_year INTEGER,
  consent_id TEXT NOT NULL REFERENCES avr_billing_consents(consent_id) ON DELETE RESTRICT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  revoked_at TEXT,
  UNIQUE(provider,provider_token_fingerprint)
);

CREATE INDEX IF NOT EXISTS idx_billing_payment_methods_customer
  ON avr_billing_payment_methods(customer_id,status,created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS idx_billing_payment_methods_default
  ON avr_billing_payment_methods(customer_id,provider)
  WHERE is_default=1 AND status='active';

CREATE TABLE IF NOT EXISTS avr_billing_agreements (
  agreement_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  provider TEXT NOT NULL CHECK(provider IN ('paypal','stripe')),
  provider_customer_id TEXT,
  provider_agreement_id TEXT,
  payment_method_id TEXT NOT NULL REFERENCES avr_billing_payment_methods(payment_method_id) ON DELETE RESTRICT,
  consent_id TEXT NOT NULL REFERENCES avr_billing_consents(consent_id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL,
  amount_cents INTEGER NOT NULL CHECK(amount_cents>0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  interval_unit TEXT NOT NULL CHECK(interval_unit IN ('day','week','month','year')),
  interval_count INTEGER NOT NULL DEFAULT 1 CHECK(interval_count>0),
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','active','past_due','paused','canceled','expired')),
  current_period_start TEXT,
  current_period_end TEXT,
  next_charge_at TEXT,
  cancel_at_period_end INTEGER NOT NULL DEFAULT 0 CHECK(cancel_at_period_end IN (0,1)),
  failed_attempts INTEGER NOT NULL DEFAULT 0 CHECK(failed_attempts>=0),
  retry_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  canceled_at TEXT,
  UNIQUE(provider,provider_agreement_id)
);

CREATE INDEX IF NOT EXISTS idx_billing_agreements_due
  ON avr_billing_agreements(provider,status,next_charge_at);
CREATE INDEX IF NOT EXISTS idx_billing_agreements_customer
  ON avr_billing_agreements(customer_id,status,created_at DESC);

CREATE TABLE IF NOT EXISTS avr_billing_payment_attempts (
  attempt_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  provider TEXT NOT NULL CHECK(provider IN ('paypal','stripe')),
  payment_method_id TEXT REFERENCES avr_billing_payment_methods(payment_method_id) ON DELETE RESTRICT,
  agreement_id TEXT REFERENCES avr_billing_agreements(agreement_id) ON DELETE RESTRICT,
  purpose TEXT NOT NULL CHECK(purpose IN ('initial_membership','membership_renewal','setup_fee','minute_topup','automatic_topup','refund')),
  idempotency_key TEXT NOT NULL UNIQUE,
  provider_order_id TEXT,
  provider_capture_id TEXT,
  amount_cents INTEGER NOT NULL CHECK(amount_cents>=0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','processing','succeeded','failed','requires_action','canceled','refunded','reversed')),
  period_key TEXT,
  base_minutes INTEGER NOT NULL DEFAULT 0 CHECK(base_minutes>=0),
  bonus_minutes INTEGER NOT NULL DEFAULT 0 CHECK(bonus_minutes>=0),
  failure_code TEXT,
  failure_message TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  paid_at TEXT,
  UNIQUE(provider,provider_order_id),
  UNIQUE(provider,provider_capture_id)
);

CREATE INDEX IF NOT EXISTS idx_billing_payment_attempts_customer
  ON avr_billing_payment_attempts(customer_id,created_at DESC);
CREATE INDEX IF NOT EXISTS idx_billing_payment_attempts_agreement
  ON avr_billing_payment_attempts(agreement_id,status,created_at DESC);
