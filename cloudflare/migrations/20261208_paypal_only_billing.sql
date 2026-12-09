-- PayPal-only billing foundation. Additive/provider-neutral; historical Stripe IDs
-- remain for audit only and are never required by new PayPal transactions.
ALTER TABLE avr_billing_catalog ADD COLUMN paypal_product_id TEXT;
ALTER TABLE avr_billing_catalog ADD COLUMN paypal_plan_id TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_catalog_paypal_plan_uq
  ON avr_billing_catalog(paypal_plan_id) WHERE paypal_plan_id IS NOT NULL;

-- Rebuild membership rows so a verified PayPal subscription can become active
-- without fabricating Stripe customer/subscription/price identifiers.
CREATE TABLE avr_customer_memberships_paypal_new (
  membership_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  status TEXT NOT NULL CHECK(status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused','canceled','incomplete_expired')),
  payment_provider TEXT NOT NULL DEFAULT 'stripe' CHECK(payment_provider IN ('stripe','paypal')),
  provider_customer_id TEXT,
  provider_subscription_id TEXT UNIQUE,
  provider_plan_id TEXT,
  stripe_customer_id TEXT,
  stripe_subscription_id TEXT UNIQUE,
  stripe_price_id TEXT,
  amount_cents INTEGER NOT NULL CHECK(amount_cents >= 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  interval_unit TEXT NOT NULL DEFAULT 'month' CHECK(interval_unit IN ('day','week','month','year')),
  interval_count INTEGER NOT NULL DEFAULT 1 CHECK(interval_count > 0),
  current_period_start TEXT,
  current_period_end TEXT,
  cancel_at_period_end INTEGER NOT NULL DEFAULT 0 CHECK(cancel_at_period_end IN (0,1)),
  canceled_at TEXT,
  pause_collection_behavior TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  billing_clock_started_at TEXT,
  went_live_at TEXT,
  CHECK(
    status NOT IN ('active','trialing')
    OR (
      payment_provider='paypal'
      AND provider_customer_id IS NOT NULL
      AND provider_subscription_id IS NOT NULL
      AND provider_plan_id IS NOT NULL
    )
    OR (
      payment_provider='stripe'
      AND stripe_customer_id IS NOT NULL
      AND stripe_subscription_id IS NOT NULL
      AND stripe_price_id IS NOT NULL
    )
  )
);
INSERT INTO avr_customer_memberships_paypal_new (
  membership_id,customer_id,membership_key,status,payment_provider,
  provider_customer_id,provider_subscription_id,provider_plan_id,
  stripe_customer_id,stripe_subscription_id,stripe_price_id,amount_cents,currency,
  interval_unit,interval_count,current_period_start,current_period_end,
  cancel_at_period_end,canceled_at,pause_collection_behavior,metadata_json,
  created_at,updated_at,billing_clock_started_at,went_live_at
)
SELECT membership_id,customer_id,membership_key,status,'stripe',
  stripe_customer_id,stripe_subscription_id,stripe_price_id,
  stripe_customer_id,stripe_subscription_id,stripe_price_id,amount_cents,currency,
  interval_unit,interval_count,current_period_start,current_period_end,
  cancel_at_period_end,canceled_at,pause_collection_behavior,metadata_json,
  created_at,updated_at,billing_clock_started_at,went_live_at
FROM avr_customer_memberships;
DROP TABLE avr_customer_memberships;
ALTER TABLE avr_customer_memberships_paypal_new RENAME TO avr_customer_memberships;
CREATE UNIQUE INDEX IF NOT EXISTS avr_customer_memberships_one_current_idx
  ON avr_customer_memberships(customer_id)
  WHERE status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused');
CREATE INDEX IF NOT EXISTS avr_customer_memberships_status_period_idx
  ON avr_customer_memberships(status,current_period_end);
CREATE INDEX IF NOT EXISTS avr_customer_memberships_provider_idx
  ON avr_customer_memberships(payment_provider,provider_subscription_id);

ALTER TABLE avr_billing_checkout_intents ADD COLUMN paypal_order_id TEXT;
ALTER TABLE avr_billing_checkout_intents ADD COLUMN paypal_subscription_id TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_checkout_paypal_order_uq
  ON avr_billing_checkout_intents(paypal_order_id) WHERE paypal_order_id IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_checkout_paypal_subscription_uq
  ON avr_billing_checkout_intents(paypal_subscription_id) WHERE paypal_subscription_id IS NOT NULL;

ALTER TABLE avr_minute_bundle_purchases ADD COLUMN paypal_order_id TEXT;
ALTER TABLE avr_minute_bundle_purchases ADD COLUMN paypal_capture_id TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS avr_minute_bundle_paypal_order_uq
  ON avr_minute_bundle_purchases(paypal_order_id) WHERE paypal_order_id IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS avr_minute_bundle_paypal_capture_uq
  ON avr_minute_bundle_purchases(paypal_capture_id) WHERE paypal_capture_id IS NOT NULL;

ALTER TABLE avr_customer_auto_topup_attempts ADD COLUMN paypal_order_id TEXT;
ALTER TABLE avr_customer_auto_topup_attempts ADD COLUMN paypal_capture_id TEXT;
ALTER TABLE avr_customer_auto_topup_attempts ADD COLUMN paypal_payment_token_id TEXT;
CREATE UNIQUE INDEX IF NOT EXISTS avr_auto_topup_paypal_capture_uq
  ON avr_customer_auto_topup_attempts(paypal_capture_id) WHERE paypal_capture_id IS NOT NULL;

-- Store only PayPal's opaque vault token. The raw payment instrument is never stored.
-- Automatic top-ups remain disabled until the PayPal vault + required RDA flow is live.
CREATE TABLE IF NOT EXISTS avr_paypal_payment_tokens (
  token_record_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  paypal_customer_id TEXT NOT NULL,
  paypal_payment_token_id TEXT NOT NULL UNIQUE,
  payment_source_type TEXT NOT NULL CHECK(payment_source_type IN ('paypal','card')),
  status TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','deleted','revoked')),
  consent_event_id TEXT NOT NULL,
  consented_at TEXT NOT NULL,
  deleted_at TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_paypal_payment_tokens_customer_status_idx
  ON avr_paypal_payment_tokens(customer_id,status);

-- A plan variant is distinct for first checkout (with setup fee) and renewals
-- (no setup fee). The Worker must verify plan details against this snapshot.
CREATE TABLE IF NOT EXISTS avr_paypal_plan_catalog (
  plan_key TEXT PRIMARY KEY,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  paypal_product_id TEXT NOT NULL,
  paypal_plan_id TEXT NOT NULL UNIQUE,
  membership_amount_cents INTEGER NOT NULL CHECK(membership_amount_cents>0),
  setup_fee_cents INTEGER NOT NULL DEFAULT 0 CHECK(setup_fee_cents IN (0,6969)),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  interval_unit TEXT NOT NULL DEFAULT 'month' CHECK(interval_unit='month'),
  interval_count INTEGER NOT NULL DEFAULT 1 CHECK(interval_count=1),
  status TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','retired')),
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_paypal_plan_catalog_key_status_idx
  ON avr_paypal_plan_catalog(catalog_key,status);


-- PayPal webhook deliveries are tracked independently from the legacy event log.
-- Failed processing remains retryable; only processed events are considered complete.
CREATE TABLE IF NOT EXISTS avr_paypal_webhook_events (
  event_id TEXT PRIMARY KEY,
  event_type TEXT NOT NULL,
  resource_id TEXT,
  status TEXT NOT NULL DEFAULT 'received' CHECK(status IN ('received','processing','processed','failed')),
  attempts INTEGER NOT NULL DEFAULT 0 CHECK(attempts>=0),
  last_error TEXT,
  payload_sha256 TEXT,
  received_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  processed_at TEXT,
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_paypal_webhook_events_status_idx
  ON avr_paypal_webhook_events(status,received_at);
