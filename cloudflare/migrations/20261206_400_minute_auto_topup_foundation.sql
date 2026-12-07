-- Star69AI new-customer pricing: 400 expiring included minutes and three permanent purchased-minute bundles.
-- Existing production customer agreements and balances are not migrated by this file.
-- The new catalog is deliberately held in draft until matching Stripe Price IDs are verified.

UPDATE avr_billing_catalog
SET status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.superseded_by_20261206_pricing','true')
WHERE item_type='minute_bundle';

UPDATE avr_billing_catalog
SET minutes_granted=400,
    description='One managed receptionist membership with 400 included voice minutes per paid billing cycle. Included minutes expire at the end of that cycle.',
    status='draft',is_public=0,
    metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.included_minutes_per_paid_month',400,'$.included_minutes_expire',true)
WHERE catalog_key IN ('membership_standard','membership_prepaid_6','membership_prepaid_12');

UPDATE avr_billing_catalog
SET display_name='100-minute bundle',description='One-time purchased voice-minute bundle. Purchased minutes never expire.',
    amount_cents=4900,minutes_granted=100,billing_type='one_time',interval_unit=NULL,interval_count=NULL,
    status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,sort_order=110,
    metadata_json='{"price_status":"founder_approved_provider_price_setup_pending","bonus_minutes_manual":0,"bonus_minutes_auto_percent":10}'
WHERE catalog_key='minutes_100';

UPDATE avr_billing_catalog
SET display_name='300-minute bundle',description='One-time purchased voice-minute bundle. Purchased minutes never expire.',
    amount_cents=12900,minutes_granted=300,billing_type='one_time',interval_unit=NULL,interval_count=NULL,
    status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,sort_order=120,
    metadata_json='{"price_status":"founder_approved_provider_price_setup_pending","bonus_minutes_manual":0,"bonus_minutes_auto_percent":10}'
WHERE catalog_key='minutes_300';

UPDATE avr_billing_catalog
SET display_name='600-minute bundle',description='One-time purchased voice-minute bundle. Purchased minutes never expire.',
    amount_cents=23400,minutes_granted=600,billing_type='one_time',interval_unit=NULL,interval_count=NULL,
    status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,sort_order=130,
    metadata_json='{"price_status":"founder_approved_provider_price_setup_pending","bonus_minutes_manual":0,"bonus_minutes_auto_percent":10}'
WHERE catalog_key='minutes_600';

-- Customer-authorized automatic reload configuration. Disabled by default.
-- This is a persistence foundation only; do not expose an enabled toggle until the
-- off-session Stripe payment, idempotency, spending-cap and notification lifecycle is tested.
CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_settings (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,
  enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),
  catalog_key TEXT REFERENCES avr_billing_catalog(catalog_key),
  threshold_minutes INTEGER NOT NULL DEFAULT 20 CHECK(threshold_minutes BETWEEN 1 AND 600),
  monthly_limit_cents INTEGER NOT NULL DEFAULT 0 CHECK(monthly_limit_cents >= 0),
  current_month_key TEXT,
  current_month_spent_cents INTEGER NOT NULL DEFAULT 0 CHECK(current_month_spent_cents >= 0),
  bonus_percent INTEGER NOT NULL DEFAULT 10 CHECK(bonus_percent=10),
  consent_version TEXT,
  consented_at TEXT,
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(enabled=0 OR (catalog_key IS NOT NULL AND monthly_limit_cents>0 AND consent_version IS NOT NULL AND consented_at IS NOT NULL))
);

CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_attempts (
  attempt_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  stripe_payment_intent_id TEXT UNIQUE,
  idempotency_key TEXT NOT NULL UNIQUE,
  base_minutes INTEGER NOT NULL CHECK(base_minutes>0),
  bonus_minutes INTEGER NOT NULL CHECK(bonus_minutes>=0),
  total_minutes INTEGER NOT NULL CHECK(total_minutes=base_minutes+bonus_minutes),
  amount_cents INTEGER NOT NULL CHECK(amount_cents>0),
  period_key TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('pending','processing','succeeded','failed','requires_action','canceled')),
  failure_code TEXT,
  failure_message TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_customer_auto_topup_attempts_customer_idx
  ON avr_customer_auto_topup_attempts(customer_id,created_at DESC);
CREATE INDEX IF NOT EXISTS avr_customer_auto_topup_attempts_period_idx
  ON avr_customer_auto_topup_attempts(customer_id,period_key,status);
