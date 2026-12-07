-- AIVirtualReceptionist platform tables; run against existing avr-trust-lab D1.
CREATE TABLE IF NOT EXISTS avr_customers (id TEXT PRIMARY KEY, business_name TEXT NOT NULL, contact_name TEXT, email TEXT NOT NULL, phone TEXT, clerk_user_id TEXT UNIQUE, status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','active','suspended','closed')), plan_key TEXT CHECK(plan_key IN ('starter','growth','pro')), stripe_customer_id TEXT UNIQUE, stripe_subscription_id TEXT, subscription_status TEXT, current_period_end TEXT, included_minutes INTEGER NOT NULL DEFAULT 0, admin_notes TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_agents (agent_id TEXT PRIMARY KEY, agent_name TEXT, customer_id TEXT, voice_id TEXT, language TEXT, status TEXT NOT NULL DEFAULT 'active', raw_json TEXT, synced_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_numbers (phone_number TEXT PRIMARY KEY, nickname TEXT, customer_id TEXT, agent_id TEXT, phone_number_type TEXT, raw_json TEXT, synced_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_calls (call_id TEXT PRIMARY KEY, customer_id TEXT, agent_id TEXT, phone_number TEXT, from_number TEXT, to_number TEXT, direction TEXT, call_status TEXT, duration_ms INTEGER, start_timestamp INTEGER, end_timestamp INTEGER, transcript TEXT, recording_url TEXT, call_summary TEXT, user_sentiment TEXT, disconnection_reason TEXT, raw_json TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE INDEX IF NOT EXISTS avr_calls_customer_date_idx ON avr_calls(customer_id,start_timestamp DESC);
CREATE TABLE IF NOT EXISTS avr_billing_events (event_id TEXT PRIMARY KEY, customer_id TEXT, event_type TEXT NOT NULL, event_created INTEGER, payload_json TEXT, processed_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE TABLE IF NOT EXISTS avr_webhook_events (provider TEXT NOT NULL, event_id TEXT NOT NULL, received_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), PRIMARY KEY(provider,event_id));
CREATE TABLE IF NOT EXISTS avr_admin_audit (id TEXT PRIMARY KEY, admin_user_id TEXT NOT NULL, action TEXT NOT NULL, customer_id TEXT, detail_json TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
-- Run once against the existing avr-trust-lab D1 database before deploying the updated Worker.
CREATE TABLE IF NOT EXISTS avr_call_email_settings (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE CASCADE,
  enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),
  recipients_json TEXT NOT NULL DEFAULT '[]',
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);

CREATE TABLE IF NOT EXISTS avr_demo_requests (
 id TEXT PRIMARY KEY, contact_name TEXT NOT NULL, email TEXT NOT NULL, phone TEXT NOT NULL,
 business_name TEXT NOT NULL, industry TEXT NOT NULL, details TEXT,
 lead_source TEXT NOT NULL DEFAULT 'Website demo request',
 status TEXT NOT NULL DEFAULT 'new' CHECK(status IN ('new','reviewing','approved','creating_demo','demo_created','demo_presented','converted','declined')),
 agent_id TEXT, llm_id TEXT, customer_id TEXT, admin_notes TEXT, discovery_json TEXT, discovery_complete INTEGER NOT NULL DEFAULT 0 CHECK(discovery_complete IN (0,1)),
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
 updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE UNIQUE INDEX IF NOT EXISTS avr_demo_requests_customer_unique_idx ON avr_demo_requests(customer_id) WHERE customer_id IS NOT NULL;
CREATE INDEX IF NOT EXISTS avr_demo_requests_status_created_idx ON avr_demo_requests(status,created_at DESC);
CREATE INDEX IF NOT EXISTS avr_demo_requests_email_created_idx ON avr_demo_requests(email,created_at DESC);

-- Append-only legal acceptance and checkout evidence for Star69AI.
CREATE TABLE IF NOT EXISTS avr_checkout_evidence_events (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  onboarding_id TEXT,
  event_type TEXT NOT NULL CHECK(event_type IN ('purchase_terms_accepted','payment_confirmed')),
  email TEXT NOT NULL,
  business_name TEXT NOT NULL,
  plan_key TEXT NOT NULL,
  billing_cadence TEXT NOT NULL,
  terms_version TEXT NOT NULL,
  privacy_version TEXT NOT NULL,
  service_disclosure_version TEXT NOT NULL,
  plan_snapshot_json TEXT NOT NULL,
  acceptance_json TEXT NOT NULL,
  agreement_sha256 TEXT NOT NULL,
  turnstile_hostname TEXT,
  turnstile_action TEXT,
  ip_address TEXT,
  user_agent TEXT,
  provider TEXT,
  provider_reference TEXT,
  server_timestamp TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS avr_checkout_evidence_customer_idx ON avr_checkout_evidence_events(customer_id, server_timestamp DESC);
CREATE INDEX IF NOT EXISTS avr_checkout_evidence_onboarding_idx ON avr_checkout_evidence_events(onboarding_id, server_timestamp DESC);
CREATE TRIGGER IF NOT EXISTS avr_checkout_evidence_no_update BEFORE UPDATE ON avr_checkout_evidence_events BEGIN SELECT RAISE(ABORT, 'checkout evidence is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_checkout_evidence_no_delete BEFORE DELETE ON avr_checkout_evidence_events BEGIN SELECT RAISE(ABORT, 'checkout evidence is append-only'); END;


-- Public live demonstration agents. Also defined in migration 20261125_public_live_demo_agents.sql.
CREATE TABLE IF NOT EXISTS avr_public_demo_agents (
  slug TEXT PRIMARY KEY,
  label TEXT NOT NULL,
  agent_id TEXT NOT NULL UNIQUE,
  active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS avr_public_demo_call_events (
  id TEXT PRIMARY KEY,
  visitor_hash TEXT NOT NULL,
  demo_slug TEXT NOT NULL,
  call_id TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_public_demo_visitor_rate_idx ON avr_public_demo_call_events(visitor_hash, created_at DESC);
CREATE INDEX IF NOT EXISTS avr_public_demo_global_rate_idx ON avr_public_demo_call_events(demo_slug, created_at DESC);


-- Unified customer-controlled membership and purchased-minute billing.
-- Keep in sync with migrations/20261202_unified_99_membership_billing.sql.
-- Customer-controlled membership + purchased-minute foundation.
-- Additive only. Do NOT apply to production until the Worker/API implementation,
-- tenant-isolation tests, backup and rollback plan are approved.
-- All catalog rows are deliberately DRAFT with no price or Stripe IDs.
-- Voice usage is accounted in seconds so Star69AI can avoid per-call minute rounding.

CREATE TABLE IF NOT EXISTS avr_billing_catalog (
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
  CHECK(status<>'active' OR (amount_cents IS NOT NULL AND stripe_product_id IS NOT NULL AND stripe_price_id IS NOT NULL)),
  CHECK(is_public=0 OR (status='active' AND amount_cents IS NOT NULL AND stripe_product_id IS NOT NULL AND stripe_price_id IS NOT NULL))
);
CREATE INDEX IF NOT EXISTS avr_billing_catalog_public_idx
  ON avr_billing_catalog(item_type, status, is_public, sort_order);
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_catalog_stripe_price_uq
  ON avr_billing_catalog(stripe_price_id) WHERE stripe_price_id IS NOT NULL;

-- Existing customers have no row here and remain on the legacy billing model.
-- A row is created only for an explicitly enrolled customer-controlled account.
CREATE TABLE IF NOT EXISTS avr_customer_billing_profiles (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,
  billing_model TEXT NOT NULL CHECK(billing_model IN ('legacy_v1','customer_controlled_v1')),
  service_status TEXT NOT NULL DEFAULT 'pending' CHECK(service_status IN ('pending','active','paused','suspended','canceled')),
  calls_enabled INTEGER NOT NULL DEFAULT 0 CHECK(calls_enabled IN (0,1)),
  overage_enabled INTEGER NOT NULL DEFAULT 0 CHECK(overage_enabled IN (0,1)),
  overage_cap_cents INTEGER NOT NULL DEFAULT 0 CHECK(overage_cap_cents >= 0),
  auto_bundle_renewal_enabled INTEGER NOT NULL DEFAULT 0 CHECK(auto_bundle_renewal_enabled IN (0,1)),
  auto_bundle_catalog_key TEXT REFERENCES avr_billing_catalog(catalog_key),
  updated_by_type TEXT NOT NULL DEFAULT 'system' CHECK(updated_by_type IN ('customer','admin','system')),
  updated_by_id TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK((overage_enabled=0 AND overage_cap_cents=0) OR (overage_enabled=1 AND overage_cap_cents>0))
);
CREATE INDEX IF NOT EXISTS avr_customer_billing_profiles_model_status_idx
  ON avr_customer_billing_profiles(billing_model, service_status);

CREATE TABLE IF NOT EXISTS avr_customer_memberships (
  membership_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  status TEXT NOT NULL CHECK(status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused','canceled','incomplete_expired')),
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
  CHECK(status NOT IN ('active','trialing') OR (stripe_customer_id IS NOT NULL AND stripe_subscription_id IS NOT NULL AND stripe_price_id IS NOT NULL))
);
CREATE UNIQUE INDEX IF NOT EXISTS avr_customer_memberships_one_current_idx
  ON avr_customer_memberships(customer_id)
  WHERE status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused');
CREATE INDEX IF NOT EXISTS avr_customer_memberships_status_period_idx
  ON avr_customer_memberships(status, current_period_end);

CREATE TABLE IF NOT EXISTS avr_customer_billing_conflicts (
  conflict_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  conflict_type TEXT NOT NULL CHECK(conflict_type IN ('multiple_memberships')),
  stripe_subscription_id TEXT NOT NULL UNIQUE,
  existing_membership_id TEXT,
  status TEXT NOT NULL DEFAULT 'open' CHECK(status IN ('open','resolved')),
  details_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_customer_billing_conflicts_customer_idx
  ON avr_customer_billing_conflicts(customer_id,status,created_at DESC);


CREATE TABLE IF NOT EXISTS avr_billing_checkout_intents (
  intent_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  intent_type TEXT NOT NULL CHECK(intent_type IN ('initial_membership','membership_and_bundle','minute_bundle','recurring_bundle','addon','one_time_service')),
  membership_key TEXT REFERENCES avr_billing_catalog(catalog_key),
  bundle_key TEXT REFERENCES avr_billing_catalog(catalog_key),
  bundle_purchase_mode TEXT CHECK(bundle_purchase_mode IS NULL OR bundle_purchase_mode IN ('one_time','recurring')),
  addon_key TEXT REFERENCES avr_billing_catalog(catalog_key),
  stripe_checkout_session_id TEXT UNIQUE,
  idempotency_key TEXT NOT NULL UNIQUE,
  price_snapshot_json TEXT NOT NULL,
  consent_snapshot_json TEXT NOT NULL,
  terms_version TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','completed','expired','failed','canceled')),
  expires_at TEXT,
  completed_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(intent_type NOT IN ('initial_membership','membership_and_bundle') OR membership_key IS NOT NULL),
  CHECK(intent_type NOT IN ('membership_and_bundle','minute_bundle','recurring_bundle') OR bundle_key IS NOT NULL),
  CHECK(intent_type<>'addon' OR addon_key IS NOT NULL)
);
CREATE INDEX IF NOT EXISTS avr_billing_checkout_intents_customer_idx
  ON avr_billing_checkout_intents(customer_id, created_at DESC);
CREATE INDEX IF NOT EXISTS avr_billing_checkout_intents_status_idx
  ON avr_billing_checkout_intents(status, created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_one_pending_membership_checkout_idx
  ON avr_billing_checkout_intents(customer_id)
  WHERE status='pending' AND intent_type IN ('initial_membership','membership_and_bundle');
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_one_pending_recurring_bundle_idx
  ON avr_billing_checkout_intents(customer_id,bundle_key)
  WHERE status='pending' AND intent_type='recurring_bundle';
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_one_pending_addon_idx
  ON avr_billing_checkout_intents(customer_id,addon_key)
  WHERE status='pending' AND intent_type='addon';

CREATE TABLE IF NOT EXISTS avr_minute_bundle_purchases (
  purchase_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  purchase_type TEXT NOT NULL CHECK(purchase_type IN ('one_time','recurring')),
  stripe_checkout_session_id TEXT,
  stripe_invoice_id TEXT,
  stripe_invoice_line_id TEXT,
  stripe_subscription_id TEXT,
  stripe_subscription_item_id TEXT,
  stripe_payment_intent_id TEXT,
  source_event_id TEXT,
  idempotency_key TEXT NOT NULL UNIQUE,
  minutes_granted INTEGER NOT NULL CHECK(minutes_granted > 0),
  seconds_granted INTEGER NOT NULL CHECK(seconds_granted = minutes_granted * 60),
  amount_cents INTEGER NOT NULL CHECK(amount_cents >= 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','paid','partially_refunded','refunded','reversed','failed')),
  purchased_at TEXT,
  refunded_at TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE UNIQUE INDEX IF NOT EXISTS avr_minute_bundle_invoice_line_uq
  ON avr_minute_bundle_purchases(stripe_invoice_line_id) WHERE stripe_invoice_line_id IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS avr_minute_bundle_checkout_session_uq
  ON avr_minute_bundle_purchases(stripe_checkout_session_id) WHERE stripe_checkout_session_id IS NOT NULL;
CREATE INDEX IF NOT EXISTS avr_minute_bundle_purchases_customer_idx
  ON avr_minute_bundle_purchases(customer_id, created_at DESC);

-- Available and reserved seconds are separate so concurrent calls cannot spend
-- the same service time. Disputed seconds block new calls until reconciled.
CREATE TABLE IF NOT EXISTS avr_minute_bundle_subscriptions (
  bundle_subscription_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  stripe_customer_id TEXT,
  stripe_subscription_id TEXT NOT NULL UNIQUE,
  stripe_subscription_item_id TEXT,
  stripe_price_id TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('incomplete','active','past_due','unpaid','paused','canceled','incomplete_expired')),
  cancel_at_period_end INTEGER NOT NULL DEFAULT 0 CHECK(cancel_at_period_end IN (0,1)),
  current_period_end TEXT,
  canceled_at TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_minute_bundle_subscriptions_customer_idx
  ON avr_minute_bundle_subscriptions(customer_id, status, created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS avr_minute_bundle_subscriptions_one_current_idx
  ON avr_minute_bundle_subscriptions(customer_id, catalog_key)
  WHERE status IN ('incomplete','active','past_due','unpaid','paused');

CREATE TABLE IF NOT EXISTS avr_minute_balances (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,
  available_seconds INTEGER NOT NULL DEFAULT 0 CHECK(available_seconds >= 0),
  reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(reserved_seconds >= 0),
  disputed_seconds INTEGER NOT NULL DEFAULT 0 CHECK(disputed_seconds >= 0),
  lifetime_credited_seconds INTEGER NOT NULL DEFAULT 0 CHECK(lifetime_credited_seconds >= 0),
  lifetime_consumed_seconds INTEGER NOT NULL DEFAULT 0 CHECK(lifetime_consumed_seconds >= 0),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);

CREATE TABLE IF NOT EXISTS avr_minute_ledger (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  event_type TEXT NOT NULL CHECK(event_type IN ('bundle_credit','usage_debit','refund_reversal','chargeback_reversal','admin_credit','admin_debit','legacy_migration_credit','promotional_credit','promotional_expiry','cancellation_forfeit')),
  delta_seconds INTEGER NOT NULL CHECK(delta_seconds <> 0),
  source_type TEXT NOT NULL CHECK(source_type IN ('stripe_invoice_line','stripe_checkout_session','stripe_refund','stripe_dispute','retell_call','admin','migration','promotion','system')),
  source_reference TEXT NOT NULL,
  idempotency_key TEXT NOT NULL UNIQUE,
  available_after_seconds INTEGER NOT NULL,
  reserved_after_seconds INTEGER NOT NULL,
  disputed_after_seconds INTEGER NOT NULL,
  actor_type TEXT NOT NULL DEFAULT 'system' CHECK(actor_type IN ('customer','admin','provider','system')),
  actor_id TEXT,
  detail_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_minute_ledger_customer_date_idx
  ON avr_minute_ledger(customer_id, created_at DESC);
CREATE INDEX IF NOT EXISTS avr_minute_ledger_source_idx
  ON avr_minute_ledger(source_type, source_reference);
CREATE TRIGGER IF NOT EXISTS avr_minute_ledger_no_update
  BEFORE UPDATE ON avr_minute_ledger
  BEGIN SELECT RAISE(ABORT, 'minute ledger is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_minute_ledger_no_delete
  BEFORE DELETE ON avr_minute_ledger
  BEGIN SELECT RAISE(ABORT, 'minute ledger is append-only'); END;

CREATE TABLE IF NOT EXISTS avr_minute_reservations (
  call_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  reserved_seconds INTEGER NOT NULL CHECK(reserved_seconds > 0),
  settled_seconds INTEGER NOT NULL DEFAULT 0 CHECK(settled_seconds >= 0),
  status TEXT NOT NULL DEFAULT 'reserved' CHECK(status IN ('reserved','settled','released','expired','rejected')),
  expires_at INTEGER NOT NULL,
  provider_event_id TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(settled_seconds <= reserved_seconds)
);
CREATE INDEX IF NOT EXISTS avr_minute_reservations_customer_status_idx
  ON avr_minute_reservations(customer_id, status, expires_at);

CREATE TABLE IF NOT EXISTS avr_customer_addon_entitlements (
  entitlement_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  status TEXT NOT NULL CHECK(status IN ('pending','active','past_due','paused','canceled','expired')),
  stripe_subscription_id TEXT,
  stripe_subscription_item_id TEXT,
  stripe_price_id TEXT,
  quantity INTEGER NOT NULL DEFAULT 1 CHECK(quantity > 0),
  usage_cap INTEGER CHECK(usage_cap IS NULL OR usage_cap >= 0),
  current_period_end TEXT,
  activated_at TEXT,
  canceled_at TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE UNIQUE INDEX IF NOT EXISTS avr_customer_addon_entitlements_one_active_idx
  ON avr_customer_addon_entitlements(customer_id, catalog_key)
  WHERE status IN ('pending','active','past_due','paused');
CREATE INDEX IF NOT EXISTS avr_customer_addon_entitlements_customer_idx
  ON avr_customer_addon_entitlements(customer_id, status, created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS avr_customer_addon_entitlements_subscription_idx
  ON avr_customer_addon_entitlements(stripe_subscription_id) WHERE stripe_subscription_id IS NOT NULL;

CREATE TABLE IF NOT EXISTS avr_billing_consent_events (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  event_type TEXT NOT NULL CHECK(event_type IN ('membership_selected','bundle_selected','recurring_bundle_opt_in','recurring_bundle_opt_out','overage_opt_in','overage_opt_out','spending_cap_changed','membership_paused','membership_resumed','membership_canceled','agent_deactivated','agent_reactivated','number_retention_selected','checkout_terms_accepted','billing_terms_accepted','service_calls_disabled','service_calls_enabled','addon_selected','recurring_addon_opt_in','addon_canceled','recurring_bundle_canceled')),
  affirmative_action TEXT NOT NULL,
  terms_version TEXT,
  price_snapshot_json TEXT NOT NULL DEFAULT '{}',
  related_entity_type TEXT,
  related_entity_id TEXT,
  actor_type TEXT NOT NULL CHECK(actor_type IN ('customer','admin','system')),
  actor_id TEXT,
  request_reference TEXT,
  payload_json TEXT NOT NULL DEFAULT '{}',
  server_timestamp TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_billing_consent_customer_date_idx
  ON avr_billing_consent_events(customer_id, server_timestamp DESC);
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_membership_cancel_consent_idx
  ON avr_billing_consent_events(customer_id,request_reference)
  WHERE event_type='membership_canceled' AND request_reference IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_bundle_cancel_consent_idx
  ON avr_billing_consent_events(customer_id,request_reference)
  WHERE event_type IN ('recurring_bundle_opt_out','recurring_bundle_canceled') AND request_reference IS NOT NULL;
CREATE UNIQUE INDEX IF NOT EXISTS avr_billing_addon_cancel_consent_idx
  ON avr_billing_consent_events(customer_id,request_reference)
  WHERE event_type='addon_canceled' AND request_reference IS NOT NULL;
CREATE INDEX IF NOT EXISTS avr_billing_consent_related_idx
  ON avr_billing_consent_events(customer_id, related_entity_type, related_entity_id);
CREATE TRIGGER IF NOT EXISTS avr_billing_consent_no_update
  BEFORE UPDATE ON avr_billing_consent_events
  BEGIN SELECT RAISE(ABORT, 'billing consent evidence is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_billing_consent_no_delete
  BEFORE DELETE ON avr_billing_consent_events
  BEGIN SELECT RAISE(ABORT, 'billing consent evidence is append-only'); END;

-- New customer-controlled commission rows must explicitly identify eligible
-- membership revenue. Existing rows keep their legacy basis and amounts.
ALTER TABLE partner_commissions
  ADD COLUMN commission_basis TEXT NOT NULL DEFAULT 'legacy_subscription';
ALTER TABLE partner_commissions
  ADD COLUMN eligible_revenue_cents INTEGER NOT NULL DEFAULT 0 CHECK(eligible_revenue_cents >= 0);
ALTER TABLE partner_commissions
  ADD COLUMN pricing_model_version TEXT NOT NULL DEFAULT 'legacy_v1';

-- Draft catalog entries only. Final prices and Stripe IDs are intentionally blank.
-- Founder-approved prices are recorded as DRAFT until provider products/prices,
-- prepaid monthly grant scheduling, Worker integration and launch gates are verified.
INSERT OR IGNORE INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,interval_unit,interval_count,minutes_granted,status,is_public,commissionable,sort_order,metadata_json)
VALUES
('membership_standard','membership','Star69AI Managed Membership','One managed receptionist membership with 400 included minutes per paid membership month.','recurring',9900,'usd','month',1,400,'draft',0,1,10,'{"price_status":"founder_approved_provider_setup_pending","included_minutes_per_paid_month":400}'),
('minutes_50','minute_bundle','50-minute bundle','One-time purchased voice-minute service bundle.','one_time',2500,'usd',NULL,NULL,50,'draft',0,0,110,'{"price_status":"founder_approved_provider_setup_pending"}'),
('minutes_100','minute_bundle','100-minute bundle','One-time purchased voice-minute service bundle.','one_time',4500,'usd',NULL,NULL,100,'draft',0,0,120,'{"price_status":"founder_approved_provider_setup_pending"}'),
('minutes_300','minute_bundle','300-minute bundle','One-time purchased voice-minute service bundle.','one_time',11000,'usd',NULL,NULL,300,'draft',0,0,130,'{"price_status":"founder_approved_provider_setup_pending"}'),
('minutes_600','minute_bundle','600-minute bundle','One-time purchased voice-minute service bundle.','one_time',16000,'usd',NULL,NULL,600,'draft',0,0,140,'{"price_status":"founder_approved_provider_setup_pending"}'),
('minutes_1200','minute_bundle','1,200-minute bundle','One-time purchased voice-minute service bundle.','one_time',25000,'usd',NULL,NULL,1200,'draft',0,0,150,'{"price_status":"founder_approved_margin_review_pending"}');


-- Separate monthly included minutes from purchased Minute Vault balances.
-- This migration only creates entitlement records; the call allocation/settlement
-- integration remains gated and must be completed before enabling the feature.
CREATE TABLE IF NOT EXISTS avr_included_minute_periods (
  period_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  period_key TEXT NOT NULL,
  starts_at TEXT NOT NULL,
  ends_at TEXT NOT NULL,
  granted_seconds INTEGER NOT NULL CHECK(granted_seconds > 0),
  available_seconds INTEGER NOT NULL CHECK(available_seconds >= 0),
  reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(reserved_seconds >= 0),
  consumed_seconds INTEGER NOT NULL DEFAULT 0 CHECK(consumed_seconds >= 0),
  status TEXT NOT NULL CHECK(status IN ('active','expired','suspended','reversed')),
  idempotency_key TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(available_seconds + reserved_seconds + consumed_seconds <= granted_seconds),
  UNIQUE(customer_id,membership_id,period_key)
);
CREATE INDEX IF NOT EXISTS avr_included_period_customer_active_idx
  ON avr_included_minute_periods(customer_id,status,ends_at);
CREATE TABLE IF NOT EXISTS avr_included_minute_ledger (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  period_key TEXT NOT NULL,
  event_type TEXT NOT NULL CHECK(event_type IN ('monthly_grant','usage_debit','reservation_release','expiry','payment_reversal','admin_adjustment')),
  delta_seconds INTEGER NOT NULL CHECK(delta_seconds <> 0),
  idempotency_key TEXT NOT NULL UNIQUE,
  available_after_seconds INTEGER NOT NULL CHECK(available_after_seconds >= 0),
  reserved_after_seconds INTEGER NOT NULL CHECK(reserved_after_seconds >= 0),
  detail_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_included_ledger_customer_date_idx
  ON avr_included_minute_ledger(customer_id,created_at DESC);
CREATE TRIGGER IF NOT EXISTS avr_included_minute_ledger_no_update
  BEFORE UPDATE ON avr_included_minute_ledger
  BEGIN SELECT RAISE(ABORT,'included-minute ledger is append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_included_minute_ledger_no_delete
  BEFORE DELETE ON avr_included_minute_ledger
  BEGIN SELECT RAISE(ABORT,'included-minute ledger is append-only'); END;


-- Persist the source split for each active call reservation so included
-- minutes can be released/settled independently from purchased Minute Vault time.
ALTER TABLE avr_minute_reservations ADD COLUMN included_period_id TEXT;
ALTER TABLE avr_minute_reservations ADD COLUMN included_reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(included_reserved_seconds >= 0);
ALTER TABLE avr_minute_reservations ADD COLUMN bundle_reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(bundle_reserved_seconds >= 0);
CREATE INDEX IF NOT EXISTS avr_minute_reservations_included_period_idx
  ON avr_minute_reservations(included_period_id,status);


-- Add six- and twelve-month prepaid membership catalog options.
-- Entries remain draft/non-public until verified Stripe recurring prices exist.
INSERT OR IGNORE INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,interval_unit,interval_count,minutes_granted,status,is_public,commissionable,sort_order,metadata_json)
VALUES
('membership_prepaid_6','membership','Star69AI 6-Month Prepaid Membership','Six months prepaid for $495; one month free. Includes a separate 400-minute allowance for each paid month.','recurring',49500,'usd','month',6,400,'draft',0,1,11,'{"price_status":"founder_approved_provider_setup_pending","prepaid_months":6,"included_minutes_per_month":400,"setup_fee_waived":true}'),
('membership_prepaid_12','membership','Star69AI 12-Month Prepaid Membership','Twelve months prepaid for $990; two months free. Includes a separate 200-minute allowance for each paid month.','recurring',99000,'usd','month',12,400,'draft',0,1,12,'{"price_status":"founder_approved_provider_setup_pending","prepaid_months":12,"included_minutes_per_month":400,"setup_fee_waived":true}');


-- Star69AI 2026-12-06 new-customer pricing and optional auto-top-up foundation.
-- Keep in sync with migrations/20261206_400_minute_auto_topup_foundation.sql.
UPDATE avr_billing_catalog SET status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.superseded_by_20261206_pricing','true') WHERE item_type='minute_bundle';
UPDATE avr_billing_catalog SET minutes_granted=400,description='One managed receptionist membership with 400 included voice minutes per paid billing cycle. Included minutes expire at the end of that cycle.',status='draft',is_public=0,metadata_json=json_set(COALESCE(metadata_json,'{}'),'$.included_minutes_per_paid_month',400,'$.included_minutes_expire',true) WHERE catalog_key='membership_standard';
UPDATE avr_billing_catalog SET display_name='100-minute bundle',description='One-time purchased voice-minute bundle. Purchased minutes never expire.',amount_cents=4900,minutes_granted=100,billing_type='one_time',interval_unit=NULL,interval_count=NULL,status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,sort_order=110,metadata_json='{"price_status":"founder_approved_provider_price_setup_pending","bonus_minutes_manual":0,"bonus_minutes_auto_percent":10}' WHERE catalog_key='minutes_100';
UPDATE avr_billing_catalog SET display_name='300-minute bundle',description='One-time purchased voice-minute bundle. Purchased minutes never expire.',amount_cents=12900,minutes_granted=300,billing_type='one_time',interval_unit=NULL,interval_count=NULL,status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,sort_order=120,metadata_json='{"price_status":"founder_approved_provider_price_setup_pending","bonus_minutes_manual":0,"bonus_minutes_auto_percent":10}' WHERE catalog_key='minutes_300';
UPDATE avr_billing_catalog SET display_name='600-minute bundle',description='One-time purchased voice-minute bundle. Purchased minutes never expire.',amount_cents=23400,minutes_granted=600,billing_type='one_time',interval_unit=NULL,interval_count=NULL,status='draft',is_public=0,stripe_product_id=NULL,stripe_price_id=NULL,sort_order=130,metadata_json='{"price_status":"founder_approved_provider_price_setup_pending","bonus_minutes_manual":0,"bonus_minutes_auto_percent":10}' WHERE catalog_key='minutes_600';
CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_settings (customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),catalog_key TEXT REFERENCES avr_billing_catalog(catalog_key),threshold_minutes INTEGER NOT NULL DEFAULT 20 CHECK(threshold_minutes BETWEEN 1 AND 600),monthly_limit_cents INTEGER NOT NULL DEFAULT 0 CHECK(monthly_limit_cents>=0),current_month_key TEXT,current_month_spent_cents INTEGER NOT NULL DEFAULT 0 CHECK(current_month_spent_cents>=0),bonus_percent INTEGER NOT NULL DEFAULT 10 CHECK(bonus_percent=10),consent_version TEXT,consented_at TEXT,updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),CHECK(enabled=0 OR (catalog_key IS NOT NULL AND monthly_limit_cents>0 AND consent_version IS NOT NULL AND consented_at IS NOT NULL)));
CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_attempts (attempt_id TEXT PRIMARY KEY,customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),stripe_payment_intent_id TEXT UNIQUE,idempotency_key TEXT NOT NULL UNIQUE,base_minutes INTEGER NOT NULL CHECK(base_minutes>0),bonus_minutes INTEGER NOT NULL CHECK(bonus_minutes>=0),total_minutes INTEGER NOT NULL CHECK(total_minutes=base_minutes+bonus_minutes),amount_cents INTEGER NOT NULL CHECK(amount_cents>0),period_key TEXT NOT NULL,status TEXT NOT NULL CHECK(status IN ('pending','processing','succeeded','failed','requires_action','canceled')),failure_code TEXT,failure_message TEXT,created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));
CREATE INDEX IF NOT EXISTS avr_customer_auto_topup_attempts_customer_idx ON avr_customer_auto_topup_attempts(customer_id,created_at DESC);
CREATE INDEX IF NOT EXISTS avr_customer_auto_topup_attempts_period_idx ON avr_customer_auto_topup_attempts(customer_id,period_key,status);
