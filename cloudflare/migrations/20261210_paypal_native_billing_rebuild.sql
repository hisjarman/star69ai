-- PayPal-native billing schema rebuild.
--
-- Founder decision 2026-12-09: Star69AI has no customers and does not need Stripe,
-- so the Stripe-shaped billing tables may be rebuilt rather than worked around.
--
-- What this does
--   1. Rebuilds avr_billing_catalog: removes the CHECKs that required Stripe product/price
--      IDs for any active/public row; adds payment_provider, paypal_product_id, paypal_plan_id.
--      An ACTIVE recurring membership must now carry a PayPal plan ID.
--   2. Rebuilds avr_customer_memberships: removes the CHECK that required Stripe IDs for
--      active memberships; adds payment_provider, paypal_subscription_id, paypal_plan_id and
--      the PayPal 'suspended'/'expired' states. An ACTIVE PayPal membership must carry its
--      PayPal subscription and plan IDs.
--   3. Seeds the canonical four memberships (Apollo, Solaris, Atlas, Olympus) as DRAFT and
--      private. They cannot be sold until slice 3 stores real PayPal plan IDs and activates them.
--   4. Retires the old Stripe-backed membership rows' public status and clears their Stripe IDs.
--   5. Adds avr_paypal_subscription_payments: one row per PayPal sale, the idempotency key for
--      granting included minutes exactly once per paid billing cycle.
--
-- Safety
--   * Refuses to run (whole batch aborts) unless avr_customer_memberships and the tables that
--     reference it are EMPTY, and unless it has not already been applied.
--   * Uses copy -> drop -> create -> copy back (no ALTER TABLE ... RENAME), with deferred
--     foreign keys, so child tables keep pointing at avr_billing_catalog / avr_customer_memberships.
--   * Apply ONCE, to staging first. Before production: take a D1 Time Travel bookmark
--     (`wrangler d1 time-travel info <db>`), apply, then run the post-checks at the end of this file.
--   * Founder approval is required to apply this to production D1.

PRAGMA defer_foreign_keys = true;

-- ---------------------------------------------------------------- guards
CREATE TABLE _s69_rebuild_guard (
  check_name TEXT NOT NULL,
  failing_rows INTEGER NOT NULL CHECK (failing_rows = 0)
);
INSERT INTO _s69_rebuild_guard SELECT 'memberships_must_be_empty', COUNT(*) FROM avr_customer_memberships;
INSERT INTO _s69_rebuild_guard SELECT 'included_minute_periods_must_be_empty', COUNT(*) FROM avr_included_minute_periods;
INSERT INTO _s69_rebuild_guard SELECT 'included_minute_ledger_must_be_empty', COUNT(*) FROM avr_included_minute_ledger;
INSERT INTO _s69_rebuild_guard SELECT 'prepaid_membership_terms_must_be_empty', COUNT(*) FROM avr_prepaid_membership_terms;
INSERT INTO _s69_rebuild_guard SELECT 'not_already_applied', COUNT(*) FROM pragma_table_info('avr_billing_catalog') WHERE name = 'paypal_plan_id';
DROP TABLE _s69_rebuild_guard;

-- ---------------------------------------------------------------- catalog
CREATE TABLE _s69_catalog_copy AS SELECT * FROM avr_billing_catalog;
DROP TABLE avr_billing_catalog;

CREATE TABLE avr_billing_catalog (
  catalog_key TEXT PRIMARY KEY,
  item_type TEXT NOT NULL CHECK(item_type IN ('membership','minute_bundle','recurring_addon','one_time_service','usage_addon')),
  display_name TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  billing_type TEXT NOT NULL CHECK(billing_type IN ('recurring','one_time','usage','quote')),
  amount_cents INTEGER CHECK(amount_cents IS NULL OR amount_cents >= 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  interval_unit TEXT CHECK(interval_unit IS NULL OR interval_unit IN ('day','week','month','year')),
  interval_count INTEGER CHECK(interval_count IS NULL OR interval_count > 0),
  minutes_granted INTEGER NOT NULL DEFAULT 0 CHECK(minutes_granted >= 0),
  entitlement_key TEXT,
  payment_provider TEXT NOT NULL DEFAULT 'paypal' CHECK(payment_provider IN ('paypal','stripe')),
  paypal_product_id TEXT,
  paypal_plan_id TEXT,
  -- Historical only; no new Stripe objects are created.
  stripe_product_id TEXT,
  stripe_price_id TEXT,
  status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft','active','retired')),
  is_public INTEGER NOT NULL DEFAULT 0 CHECK(is_public IN (0,1)),
  commissionable INTEGER NOT NULL DEFAULT 0 CHECK(commissionable IN (0,1)),
  sort_order INTEGER NOT NULL DEFAULT 0,
  version INTEGER NOT NULL DEFAULT 1 CHECK(version > 0),
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK((billing_type='recurring' AND interval_unit IS NOT NULL AND interval_count IS NOT NULL) OR (billing_type<>'recurring' AND interval_unit IS NULL AND interval_count IS NULL)),
  CHECK(item_type<>'minute_bundle' OR minutes_granted > 0),
  CHECK(commissionable=0 OR item_type='membership'),
  CHECK(status<>'active' OR amount_cents IS NOT NULL),
  CHECK(is_public=0 OR status='active'),
  -- A membership can only be sold once PayPal knows the plan.
  CHECK(NOT (status='active' AND item_type='membership' AND billing_type='recurring')
        OR (payment_provider='paypal' AND paypal_product_id IS NOT NULL AND paypal_plan_id IS NOT NULL))
);

INSERT INTO avr_billing_catalog
  (catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,interval_unit,interval_count,
   minutes_granted,entitlement_key,payment_provider,paypal_product_id,paypal_plan_id,stripe_product_id,stripe_price_id,
   status,is_public,commissionable,sort_order,version,metadata_json,created_at,updated_at)
SELECT
  catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,interval_unit,interval_count,
  minutes_granted,entitlement_key,'paypal',NULL,NULL,
  CASE WHEN item_type='membership' AND billing_type='recurring' THEN NULL ELSE stripe_product_id END,
  CASE WHEN item_type='membership' AND billing_type='recurring' THEN NULL ELSE stripe_price_id END,
  CASE WHEN item_type='membership' AND billing_type='recurring' AND status='active' THEN 'draft' ELSE status END,
  CASE WHEN item_type='membership' AND billing_type='recurring' THEN 0 ELSE is_public END,
  commissionable,sort_order,version,
  CASE WHEN item_type='membership' AND billing_type='recurring' AND stripe_price_id IS NOT NULL
       THEN json_set(COALESCE(metadata_json,'{}'),'$.retired_stripe_price_id',stripe_price_id,'$.retired_stripe_product_id',stripe_product_id)
       ELSE metadata_json END,
  created_at,updated_at
FROM _s69_catalog_copy;
DROP TABLE _s69_catalog_copy;

CREATE INDEX avr_billing_catalog_public_idx ON avr_billing_catalog(item_type, status, is_public, sort_order);
CREATE UNIQUE INDEX avr_billing_catalog_stripe_price_uq ON avr_billing_catalog(stripe_price_id) WHERE stripe_price_id IS NOT NULL;
CREATE UNIQUE INDEX avr_billing_catalog_paypal_plan_uq ON avr_billing_catalog(paypal_plan_id) WHERE paypal_plan_id IS NOT NULL;

-- Canonical memberships (draft until PayPal plan IDs exist). Internal keys are unchanged.
INSERT INTO avr_billing_catalog
  (catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,interval_unit,interval_count,
   minutes_granted,payment_provider,status,is_public,commissionable,sort_order,version,metadata_json)
VALUES
  ('membership_beginner','membership','Apollo · Launch','Managed AI receptionist service with 200 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.','recurring',4900,'usd','month',1,200,'paypal','draft',0,0,5,1,'{"plan":"Apollo","tier":"Launch","included_minutes":200,"setup_fee_cents":6969,"pricing_model_version":"2026-12-09.canonical"}'),
  ('membership_starter','membership','Solaris · Growth','Managed AI receptionist service with 400 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.','recurring',9900,'usd','month',1,400,'paypal','draft',0,0,10,1,'{"plan":"Solaris","tier":"Growth","included_minutes":400,"setup_fee_cents":6969,"pricing_model_version":"2026-12-09.canonical"}'),
  ('membership_growth','membership','Atlas · Scale','Managed AI receptionist service with 1,000 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.','recurring',24900,'usd','month',1,1000,'paypal','draft',0,0,20,1,'{"plan":"Atlas","tier":"Scale","included_minutes":1000,"setup_fee_cents":6969,"pricing_model_version":"2026-12-09.canonical"}'),
  ('membership_scale','membership','Olympus · Enterprise','Managed AI receptionist service with 2,000 included minutes each monthly billing period. Monthly included minutes reset at renewal and do not roll over.','recurring',49900,'usd','month',1,2000,'paypal','draft',0,0,30,1,'{"plan":"Olympus","tier":"Enterprise","included_minutes":2000,"setup_fee_cents":6969,"pricing_model_version":"2026-12-09.canonical"}')
ON CONFLICT(catalog_key) DO UPDATE SET
  display_name=excluded.display_name, description=excluded.description, billing_type='recurring',
  amount_cents=excluded.amount_cents, currency='usd', interval_unit='month', interval_count=1,
  minutes_granted=excluded.minutes_granted, payment_provider='paypal', paypal_product_id=NULL, paypal_plan_id=NULL,
  stripe_product_id=NULL, stripe_price_id=NULL, status='draft', is_public=0, commissionable=0,
  sort_order=excluded.sort_order, version=avr_billing_catalog.version+1,
  metadata_json=json_patch(avr_billing_catalog.metadata_json, excluded.metadata_json),
  updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now');

-- ---------------------------------------------------------------- memberships (verified empty above)
DROP TABLE avr_customer_memberships;

CREATE TABLE avr_customer_memberships (
  membership_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  status TEXT NOT NULL CHECK(status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused','suspended','canceled','expired','incomplete_expired')),
  payment_provider TEXT NOT NULL DEFAULT 'paypal' CHECK(payment_provider IN ('paypal','stripe')),
  paypal_subscription_id TEXT UNIQUE,
  paypal_plan_id TEXT,
  paypal_payer_id TEXT,
  -- Historical only.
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
  billing_clock_started_at TEXT,
  went_live_at TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(status NOT IN ('active','trialing') OR
        (payment_provider='paypal' AND paypal_subscription_id IS NOT NULL AND paypal_plan_id IS NOT NULL) OR
        (payment_provider='stripe' AND stripe_customer_id IS NOT NULL AND stripe_subscription_id IS NOT NULL AND stripe_price_id IS NOT NULL))
);
CREATE UNIQUE INDEX avr_customer_memberships_one_current_idx
  ON avr_customer_memberships(customer_id)
  WHERE status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused','suspended');
CREATE INDEX avr_customer_memberships_status_period_idx ON avr_customer_memberships(status, current_period_end);

-- ---------------------------------------------------------------- PayPal billing-cycle ledger
CREATE TABLE avr_paypal_subscription_payments (
  payment_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  paypal_subscription_id TEXT NOT NULL,
  paypal_sale_id TEXT NOT NULL UNIQUE,
  purpose TEXT NOT NULL CHECK(purpose IN ('initial','renewal')),
  amount_cents INTEGER NOT NULL CHECK(amount_cents > 0),
  setup_fee_cents INTEGER NOT NULL DEFAULT 0 CHECK(setup_fee_cents >= 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  status TEXT NOT NULL CHECK(status IN ('completed','partially_refunded','refunded','reversed')),
  cycle_start TEXT NOT NULL,
  cycle_end TEXT NOT NULL,
  included_minutes_granted INTEGER NOT NULL DEFAULT 0 CHECK(included_minutes_granted >= 0),
  paypal_event_id TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(purpose='initial' OR setup_fee_cents=0),
  CHECK(cycle_end > cycle_start)
);
CREATE INDEX avr_paypal_subscription_payments_membership_idx ON avr_paypal_subscription_payments(membership_id, cycle_start DESC);
-- At most one initial (setup-fee-bearing) payment per membership: no double setup charge is ever recorded as valid.
CREATE UNIQUE INDEX avr_paypal_subscription_payments_one_initial_idx ON avr_paypal_subscription_payments(membership_id) WHERE purpose='initial';

-- ---------------------------------------------------------------- post-checks (run manually after apply)
-- PRAGMA foreign_key_check;                                            -- expect no rows
-- SELECT catalog_key,display_name,amount_cents,minutes_granted,status,is_public
--   FROM avr_billing_catalog WHERE item_type='membership' ORDER BY sort_order;   -- 4 canonical rows, draft, private
-- SELECT COUNT(*) FROM avr_billing_catalog WHERE item_type='membership' AND status='active';  -- expect 0
