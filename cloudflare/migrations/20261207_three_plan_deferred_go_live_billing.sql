-- Star69AI three-tier membership catalog, custom $0.33 minute pricing,
-- and fair managed-service billing lifecycle.
-- Existing subscription/payment history is retained. Legacy catalog entries are retired,
-- never deleted, so historical purchases remain auditable.

ALTER TABLE avr_customers
  ADD COLUMN account_lifecycle_status TEXT NOT NULL DEFAULT 'onboarding'
  CHECK(account_lifecycle_status IN ('demo','onboarding','live','canceled'));

ALTER TABLE avr_customers ADD COLUMN went_live_at TEXT;
ALTER TABLE avr_customers ADD COLUMN setup_fee_paid INTEGER NOT NULL DEFAULT 0
  CHECK(setup_fee_paid IN (0,1));

UPDATE avr_customers
SET setup_fee_paid=1
WHERE EXISTS (
  SELECT 1 FROM avr_paid_onboardings o
  WHERE o.customer_id=avr_customers.id AND o.paypal_order_purpose='setup_fee'
    AND o.setup_status='paid' AND o.paypal_capture_id IS NOT NULL
) OR EXISTS (
  SELECT 1 FROM avr_customer_setup_fee_payments p
  WHERE p.customer_id=avr_customers.id AND p.status='paid'
) OR EXISTS (
  SELECT 1 FROM avr_setup_invoices i
  WHERE i.customer_id=avr_customers.id AND i.status='paid'
    AND i.amount_due_cents=6900 AND lower(i.admin_note) LIKE '%paypal%'
);

ALTER TABLE avr_customer_memberships ADD COLUMN billing_clock_started_at TEXT;
ALTER TABLE avr_customer_memberships ADD COLUMN went_live_at TEXT;

UPDATE avr_customers
SET account_lifecycle_status = CASE
  WHEN status IN ('closed','suspended') OR subscription_status='canceled' THEN 'canceled'
  WHEN status='active' AND subscription_status IN ('active','trialing') THEN 'live'
  ELSE 'onboarding'
END,
went_live_at = CASE
  WHEN status='active' AND subscription_status IN ('active','trialing')
    THEN COALESCE(updated_at,created_at)
  ELSE NULL
END;

CREATE INDEX IF NOT EXISTS idx_avr_customers_account_lifecycle
  ON avr_customers(account_lifecycle_status,went_live_at);

-- Retire the single-plan catalog key. Existing customer membership rows retain their
-- original catalog key and Stripe subscription references for historical reconciliation.
UPDATE avr_billing_catalog
SET status='retired',is_public=0,updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now'),
    metadata_json='{"retired_on":"2026-12-07","legacy_stripe_price_id":"price_1UiOscHY3UnchZwdx5vDRrPU","legacy_stripe_product_id":"prod_VjCfx5gl4xrU1p","superseded_by":"membership_starter","reason":"three_tier_pricing"}',
    stripe_price_id=NULL
WHERE catalog_key='membership_standard';

INSERT INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,stripe_product_id,stripe_price_id,status,
 is_public,commissionable,sort_order,version,metadata_json)
VALUES
('membership_starter','membership','Starter','Managed AI receptionist service with 400 included minutes each monthly billing period. Monthly minutes reset at renewal and do not roll over.','recurring',9900,'usd','month',1,400,'prod_VjCfx5gl4xrU1p','price_1UiOscHY3UnchZwdx5vDRrPU','active',1,1,10,2,
 '{"plan":"Starter","included_minutes":400,"monthly_minutes_expire_at_renewal":true,"setup_fee_cents":6900,"pricing_model_version":"2026-12-07.3"}'),
('membership_growth','membership','Growth','Managed AI receptionist service with 1,000 included minutes each monthly billing period. Monthly minutes reset at renewal and do not roll over.','recurring',24900,'usd','month',1,1000,'prod_VjCfx5gl4xrU1p','price_1Uk5YDHY3UnchZwdEfXpIe7x','active',1,1,20,1,
 '{"plan":"Growth","included_minutes":1000,"monthly_minutes_expire_at_renewal":true,"setup_fee_cents":6900,"pricing_model_version":"2026-12-07.3"}'),
('membership_scale','membership','Scale','Managed AI receptionist service with 2,000 included minutes each monthly billing period. Monthly minutes reset at renewal and do not roll over.','recurring',49900,'usd','month',1,2000,'prod_VjCfx5gl4xrU1p','price_1Uk5YFHY3UnchZwdrswXfgt3','active',1,1,30,1,
 '{"plan":"Scale","included_minutes":2000,"monthly_minutes_expire_at_renewal":true,"setup_fee_cents":6900,"pricing_model_version":"2026-12-07.3"}')
ON CONFLICT(catalog_key) DO UPDATE SET
 display_name=excluded.display_name,description=excluded.description,amount_cents=excluded.amount_cents,
 currency=excluded.currency,interval_unit=excluded.interval_unit,interval_count=excluded.interval_count,
 minutes_granted=excluded.minutes_granted,stripe_product_id=excluded.stripe_product_id,
 stripe_price_id=excluded.stripe_price_id,status='active',is_public=1,commissionable=1,
 sort_order=excluded.sort_order,version=excluded.version,metadata_json=excluded.metadata_json,
 updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now');

UPDATE avr_billing_catalog
SET display_name='100-minute top-up',description='One-time Minute Vault purchase: 100 base minutes at $0.33 per minute ($33). Purchased minutes expire 12 months after purchase.',
    amount_cents=3300,stripe_price_id='price_1Uk5YGHY3UnchZwdaKVNKOKO',status='active',is_public=1,
    version=2,metadata_json='{"pricing_model_version":"2026-12-07.3","purchase_type":"one_time","price_per_minute_cents":33,"bonus_percent":0,"expiry_months":12}'
WHERE catalog_key='minutes_100';

UPDATE avr_billing_catalog
SET display_name='300-minute top-up',description='One-time Minute Vault purchase: 300 base minutes at $0.33 per minute ($99). Purchased minutes expire 12 months after purchase.',
    amount_cents=9900,stripe_price_id='price_1Uk5YIHY3UnchZwd8EWmArbf',status='active',is_public=1,
    version=2,metadata_json='{"pricing_model_version":"2026-12-07.3","purchase_type":"one_time","price_per_minute_cents":33,"bonus_percent":0,"expiry_months":12}'
WHERE catalog_key='minutes_300';

UPDATE avr_billing_catalog
SET display_name='600-minute top-up',description='One-time Minute Vault purchase: 600 base minutes at $0.33 per minute ($198), plus 60 bonus minutes at no extra charge (660 total). Purchased and bonus minutes expire 12 months after purchase.',
    amount_cents=19800,stripe_price_id='price_1Uk5YKHY3UnchZwdnWOzA1nO',status='active',is_public=1,
    version=2,metadata_json='{"pricing_model_version":"2026-12-07.3","purchase_type":"one_time","price_per_minute_cents":33,"bonus_percent":10,"bonus_threshold_minutes":600,"expiry_months":12}'
WHERE catalog_key='minutes_600';

INSERT INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,minutes_granted,
 stripe_product_id,stripe_price_id,status,is_public,commissionable,sort_order,version,metadata_json)
VALUES
('custom_minutes','minute_bundle','Custom Minute Vault top-up','Customer-selected whole-minute amount at $0.33 per base minute. A single purchase of 600 or more base minutes receives 10% bonus minutes. Purchased and bonus minutes expire 12 months after purchase.','one_time',33,'usd',1,
 'prod_Vlcn63ff04o38q','price_1Uk5Y2HY3UnchZwdvrpdHZI2','active',1,0,100,1,
 '{"pricing_model_version":"2026-12-07.3","purchase_type":"one_time","price_per_minute_cents":33,"bonus_percent":10,"bonus_threshold_minutes":600,"expiry_months":12,"custom_quantity":true}')
ON CONFLICT(catalog_key) DO UPDATE SET
 display_name=excluded.display_name,description=excluded.description,amount_cents=excluded.amount_cents,
 currency=excluded.currency,minutes_granted=excluded.minutes_granted,
 stripe_product_id=excluded.stripe_product_id,stripe_price_id=excluded.stripe_price_id,
 status='active',is_public=1,version=excluded.version,metadata_json=excluded.metadata_json,
 updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now');

-- Auto-recharge uses the same $0.33/base-minute price as manual purchases.
UPDATE avr_customer_auto_topup_settings
SET updated_at=updated_at
WHERE catalog_key IN ('minutes_100','minutes_300','minutes_600');
