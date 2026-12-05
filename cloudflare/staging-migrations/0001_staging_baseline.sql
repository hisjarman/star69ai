-- Isolated staging D1 baseline generated from staging schema metadata only.
-- No source rows or customer data are included. Apply once to the empty staging D1.
CREATE TABLE avr_admin_audit (id TEXT PRIMARY KEY, admin_user_id TEXT NOT NULL, action TEXT NOT NULL, customer_id TEXT, detail_json TEXT, created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));

CREATE TABLE avr_agents (agent_id TEXT PRIMARY KEY, agent_name TEXT, customer_id TEXT, voice_id TEXT, language TEXT, status TEXT NOT NULL DEFAULT 'active', raw_json TEXT, synced_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));

CREATE TABLE avr_billing_catalog (
  catalog_key TEXT PRIMARY KEY,
  item_type TEXT NOT NULL CHECK(item_type IN ('membership','minute_bundle','recurring_addon','one_time_service','usage_addon')),
  display_name TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  billing_type TEXT NOT NULL CHECK(billing_type IN ('recurring','one_time','usage','quote')),
  amount_cents INTEGER CH --- TRUNCATED --- 1,898 chars;

CREATE TABLE avr_billing_checkout_intents (
  intent_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  intent_type TEXT NOT NULL CHECK(intent_type IN ('initial_membership','membership_and_bundle','minute_bundle','recurring_bundle','addon','one_time_service')),
  membership_key TEXT REFERENCES avr_billing_catalog(catalog_key),
  bundle --- TRUNCATED --- 1,390 chars;

CREATE TABLE avr_billing_consent_events (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  event_type TEXT NOT NULL CHECK(event_type IN ('membership_selected','bundle_selected','recurring_bundle_opt_in','recurring_bundle_opt_out','overage_opt_in','overage_opt_out','spending_cap_changed','membership_paused','membership_resumed', --- TRUNCATED --- 1,076 chars;

CREATE TABLE avr_billing_events (event_id TEXT PRIMARY KEY, customer_id TEXT, event_type TEXT NOT NULL, event_created INTEGER, payload_json TEXT, processed_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));

CREATE TABLE avr_call_email_settings (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE CASCADE,
  enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),
  recipients_json TEXT NOT NULL DEFAULT '[]',
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);

CREATE TABLE avr_calls (call_id TEXT PRIMARY KEY, customer_id TEXT, agent_id TEXT, phone_number TEXT, from_number TEXT, to_number TEXT, direction TEXT, call_status TEXT, duration_ms INTEGER, start_timestamp INTEGER, end_timestamp INTEGER, transcript TEXT, recording_url TEXT, call_summary TEXT, user_sentiment TEXT, disconnection_reason TEXT, raw_json TEXT, created_at TEXT NOT NULL DEFAULT ( --- TRUNCATED --- 430 chars;

CREATE TABLE avr_checkout_evidence_events (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL,
  onboarding_id TEXT,
  event_type TEXT NOT NULL CHECK(event_type IN ('purchase_terms_accepted','payment_confirmed')),
  email TEXT NOT NULL,
  business_name TEXT NOT NULL,
  plan_key TEXT NOT NULL,
  billing_cadence TEXT NOT NULL,
  terms_version TEXT NOT NULL,
  privacy_version --- TRUNCATED --- 713 chars;

CREATE TABLE avr_customer_addon_entitlements (
  entitlement_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  status TEXT NOT NULL CHECK(status IN ('pending','active','past_due','paused','canceled','expired')),
  stripe_subscription_id TEXT,
  stripe_subscription --- TRUNCATED --- 811 chars;

CREATE TABLE avr_customer_billing_conflicts (
  conflict_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  conflict_type TEXT NOT NULL CHECK(conflict_type IN ('multiple_memberships')),
  stripe_subscription_id TEXT NOT NULL UNIQUE,
  existing_membership_id TEXT,
  status TEXT NOT NULL DEFAULT 'open' CHECK(status IN ('open','resolved' --- TRUNCATED --- 582 chars;

CREATE TABLE avr_customer_billing_profiles (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,
  billing_model TEXT NOT NULL CHECK(billing_model IN ('legacy_v1','customer_controlled_v1')),
  service_status TEXT NOT NULL DEFAULT 'pending' CHECK(service_status IN ('pending','active','paused','suspended','canceled')),
  calls_enabled INTEGER NOT NULL DEFAULT --- TRUNCATED --- 1,134 chars;

CREATE TABLE avr_customer_memberships (
  membership_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  status TEXT NOT NULL CHECK(status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused','canceled','incomplete_expired')),
  stripe_cus --- TRUNCATED --- 1,300 chars;

CREATE TABLE avr_customers (id TEXT PRIMARY KEY, business_name TEXT NOT NULL, contact_name TEXT, email TEXT NOT NULL, phone TEXT, clerk_user_id TEXT UNIQUE, status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','active','suspended','closed')), plan_key TEXT CHECK(plan_key IN ('starter','growth','pro')), stripe_customer_id TEXT UNIQUE, stripe_subscription_id TEXT, subscription_s --- TRUNCATED --- 637 chars;

CREATE TABLE avr_demo_requests (
 id TEXT PRIMARY KEY, contact_name TEXT NOT NULL, email TEXT NOT NULL, phone TEXT NOT NULL,
 business_name TEXT NOT NULL, industry TEXT NOT NULL, details TEXT,
 lead_source TEXT NOT NULL DEFAULT 'Website demo request',
 status TEXT NOT NULL DEFAULT 'new' CHECK(status IN ('new','reviewing','approved','creating_demo','demo_created','demo_presented','conve --- TRUNCATED --- 724 chars;

CREATE TABLE avr_included_minute_ledger (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  period_key TEXT NOT NULL,
  event_type TEXT NOT NULL CHECK(event_type IN ('monthly_grant','usage_debit','reservation_release','expiry',' --- TRUNCATED --- 802 chars;

CREATE TABLE avr_included_minute_periods (
  period_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT,
  period_key TEXT NOT NULL,
  starts_at TEXT NOT NULL,
  ends_at TEXT NOT NULL,
  granted_seconds INTEGER NOT NULL CHECK(granted_seco --- TRUNCATED --- 1,022 chars;

CREATE TABLE avr_minute_balances (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,
  available_seconds INTEGER NOT NULL DEFAULT 0 CHECK(available_seconds >= 0),
  reserved_seconds INTEGER NOT NULL DEFAULT 0 CHECK(reserved_seconds >= 0),
  disputed_seconds INTEGER NOT NULL DEFAULT 0 CHECK(disputed_seconds >= 0),
  lifetime_credited_seconds INTEGER NOT NU --- TRUNCATED --- 608 chars;

CREATE TABLE avr_minute_bundle_payment_adjustments (adjustment_id TEXT PRIMARY KEY, purchase_id TEXT NOT NULL REFERENCES avr_minute_bundle_purchases(purchase_id) ON DELETE RESTRICT, customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT, adjustment_type TEXT NOT NULL CHECK(adjustment_type IN ('refund','dispute_opened','dispute_won','dispute_lost')), external_reference TE --- TRUNCATED --- 782 chars;

CREATE TABLE avr_minute_bundle_purchases (
  purchase_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  purchase_type TEXT NOT NULL CHECK(purchase_type IN ('one_time','recurring')),
  stripe_checkout_session_id TEXT,
  stripe_invoice_id TEXT,
  stripe_invoice_l --- TRUNCATED --- 1,191 chars;

CREATE TABLE avr_minute_bundle_subscriptions (
  bundle_subscription_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
  stripe_customer_id TEXT,
  stripe_subscription_id TEXT NOT NULL UNIQUE,
  stripe_subscription_item_id TEXT,
  stripe_price_id TEXT NOT NULL,
  --- TRUNCATED --- 794 chars;

CREATE TABLE avr_minute_ledger (
  event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  event_type TEXT NOT NULL CHECK(event_type IN ('bundle_credit','usage_debit','refund_reversal','chargeback_reversal','admin_credit','admin_debit','legacy_migration_credit','promotional_credit','promotional_expiry','cancellation_forfeit')),
  delta --- TRUNCATED --- 1,074 chars;

CREATE TABLE avr_minute_reservations (
  call_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  reserved_seconds INTEGER NOT NULL CHECK(reserved_seconds > 0),
  settled_seconds INTEGER NOT NULL DEFAULT 0 CHECK(settled_seconds >= 0),
  status TEXT NOT NULL DEFAULT 'reserved' CHECK(status IN ('reserved','settled','released','expired','rej --- TRUNCATED --- 856 chars;

CREATE TABLE avr_numbers (phone_number TEXT PRIMARY KEY, nickname TEXT, customer_id TEXT, agent_id TEXT, phone_number_type TEXT, raw_json TEXT, synced_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')));

CREATE TABLE avr_prepaid_membership_terms (term_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT, membership_id TEXT NOT NULL UNIQUE REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT, payment_provider TEXT NOT NULL CHECK(payment_provider='paypal'), paypal_order_id TEXT NOT NULL UNIQUE, paypal_capture_id TEXT NOT NULL UNIQUE,  --- TRUNCATED --- 997 chars;

CREATE TABLE avr_public_demo_agents (
  slug TEXT PRIMARY KEY,
  label TEXT NOT NULL,
  agent_id TEXT NOT NULL UNIQUE,
  active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);

CREATE TABLE avr_public_demo_call_events (
  id TEXT PRIMARY KEY,
  visitor_hash TEXT NOT NULL,
  demo_slug TEXT NOT NULL,
  call_id TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);

CREATE TABLE avr_stripe_dispute_cases (dispute_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT, charge_id TEXT, payment_intent_id TEXT, status TEXT NOT NULL CHECK(status IN ('open','won','lost','needs_review')), prior_service_status TEXT CHECK(prior_service_status IS NULL OR prior_service_status IN ('pending','active','paused','suspended','can --- TRUNCATED --- 721 chars;

CREATE TABLE avr_webhook_events (provider TEXT NOT NULL, event_id TEXT NOT NULL, received_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')), PRIMARY KEY(provider,event_id));

CREATE TABLE partner_commissions (id TEXT PRIMARY KEY, affiliate_application_id TEXT NOT NULL, customer_id TEXT NOT NULL, stripe_invoice_id TEXT NOT NULL, stripe_subscription_id TEXT, invoice_amount_cents INTEGER NOT NULL, commission_rate REAL NOT NULL, commission_amount_cents INTEGER NOT NULL, currency TEXT NOT NULL DEFAULT 'usd', status TEXT NOT NULL DEFAULT 'pending', invoice_paid_at TEX --- TRUNCATED --- 841 chars;

CREATE UNIQUE INDEX avr_billing_addon_cancel_consent_idx
  ON avr_billing_consent_events(customer_id,request_reference)
  WHERE event_type='addon_canceled' AND request_reference IS NOT NULL;

CREATE UNIQUE INDEX avr_billing_bundle_cancel_consent_idx
  ON avr_billing_consent_events(customer_id,request_reference)
  WHERE event_type IN ('recurring_bundle_opt_out','recurring_bundle_canceled') AND request_reference IS NOT NULL;

CREATE INDEX avr_billing_catalog_public_idx
  ON avr_billing_catalog(item_type, status, is_public, sort_order);

CREATE UNIQUE INDEX avr_billing_catalog_stripe_price_uq
  ON avr_billing_catalog(stripe_price_id) WHERE stripe_price_id IS NOT NULL;

CREATE INDEX avr_billing_checkout_intents_customer_idx
  ON avr_billing_checkout_intents(customer_id, created_at DESC);

CREATE INDEX avr_billing_checkout_intents_status_idx
  ON avr_billing_checkout_intents(status, created_at DESC);

CREATE INDEX avr_billing_consent_customer_date_idx
  ON avr_billing_consent_events(customer_id, server_timestamp DESC);

CREATE INDEX avr_billing_consent_related_idx
  ON avr_billing_consent_events(customer_id, related_entity_type, related_entity_id);

CREATE UNIQUE INDEX avr_billing_membership_cancel_consent_idx
  ON avr_billing_consent_events(customer_id,request_reference)
  WHERE event_type='membership_canceled' AND request_reference IS NOT NULL;

CREATE UNIQUE INDEX avr_billing_one_pending_addon_idx
  ON avr_billing_checkout_intents(customer_id,addon_key)
  WHERE status='pending' AND intent_type='addon';

CREATE UNIQUE INDEX avr_billing_one_pending_membership_checkout_idx
  ON avr_billing_checkout_intents(customer_id)
  WHERE status='pending' AND intent_type IN ('initial_membership','membership_and_bundle');

CREATE UNIQUE INDEX avr_billing_one_pending_recurring_bundle_idx
  ON avr_billing_checkout_intents(customer_id,bundle_key)
  WHERE status='pending' AND intent_type='recurring_bundle';

CREATE INDEX avr_calls_customer_date_idx ON avr_calls(customer_id,start_timestamp DESC);

CREATE INDEX avr_checkout_evidence_customer_idx ON avr_checkout_evidence_events(customer_id, server_timestamp DESC);

CREATE INDEX avr_checkout_evidence_onboarding_idx ON avr_checkout_evidence_events(onboarding_id, server_timestamp DESC);

CREATE INDEX avr_customer_addon_entitlements_customer_idx
  ON avr_customer_addon_entitlements(customer_id, status, created_at DESC);

CREATE UNIQUE INDEX avr_customer_addon_entitlements_one_active_idx
  ON avr_customer_addon_entitlements(customer_id, catalog_key)
  WHERE status IN ('pending','active','past_due','paused');

CREATE UNIQUE INDEX avr_customer_addon_entitlements_subscription_idx
  ON avr_customer_addon_entitlements(stripe_subscription_id) WHERE stripe_subscription_id IS NOT NULL;

CREATE INDEX avr_customer_billing_conflicts_customer_idx
  ON avr_customer_billing_conflicts(customer_id,status,created_at DESC);

CREATE INDEX avr_customer_billing_profiles_model_status_idx
  ON avr_customer_billing_profiles(billing_model, service_status);

CREATE UNIQUE INDEX avr_customer_memberships_one_current_idx
  ON avr_customer_memberships(customer_id)
  WHERE status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused');

CREATE INDEX avr_customer_memberships_status_period_idx
  ON avr_customer_memberships(status, current_period_end);

CREATE UNIQUE INDEX avr_demo_requests_customer_unique_idx ON avr_demo_requests(customer_id) WHERE customer_id IS NOT NULL;

CREATE INDEX avr_demo_requests_email_created_idx ON avr_demo_requests(email,created_at DESC);

CREATE INDEX avr_demo_requests_status_created_idx ON avr_demo_requests(status,created_at DESC);

CREATE INDEX avr_included_ledger_customer_date_idx
  ON avr_included_minute_ledger(customer_id,created_at DESC);

CREATE INDEX avr_included_period_customer_active_idx
  ON avr_included_minute_periods(customer_id,status,ends_at);

CREATE INDEX avr_minute_bundle_adjustments_customer_idx ON avr_minute_bundle_payment_adjustments(customer_id,created_at DESC);

CREATE INDEX avr_minute_bundle_adjustments_purchase_idx ON avr_minute_bundle_payment_adjustments(purchase_id,adjustment_type,created_at);

CREATE UNIQUE INDEX avr_minute_bundle_checkout_session_uq
  ON avr_minute_bundle_purchases(stripe_checkout_session_id) WHERE stripe_checkout_session_id IS NOT NULL;

CREATE UNIQUE INDEX avr_minute_bundle_invoice_line_uq
  ON avr_minute_bundle_purchases(stripe_invoice_line_id) WHERE stripe_invoice_line_id IS NOT NULL;

CREATE INDEX avr_minute_bundle_purchases_customer_idx
  ON avr_minute_bundle_purchases(customer_id, created_at DESC);

CREATE INDEX avr_minute_bundle_subscriptions_customer_idx
  ON avr_minute_bundle_subscriptions(customer_id, status, created_at DESC);

CREATE UNIQUE INDEX avr_minute_bundle_subscriptions_one_current_idx
  ON avr_minute_bundle_subscriptions(customer_id, catalog_key)
  WHERE status IN ('incomplete','active','past_due','unpaid','paused');

CREATE INDEX avr_minute_ledger_customer_date_idx
  ON avr_minute_ledger(customer_id, created_at DESC);

CREATE INDEX avr_minute_ledger_source_idx
  ON avr_minute_ledger(source_type, source_reference);

CREATE INDEX avr_minute_reservations_customer_status_idx
  ON avr_minute_reservations(customer_id, status, expires_at);

CREATE INDEX avr_minute_reservations_included_period_idx
  ON avr_minute_reservations(included_period_id,status);

CREATE INDEX avr_prepaid_membership_terms_customer_status_idx ON avr_prepaid_membership_terms(customer_id,status,ends_at);

CREATE INDEX avr_public_demo_global_rate_idx ON avr_public_demo_call_events(demo_slug, created_at DESC);

CREATE INDEX avr_public_demo_visitor_rate_idx ON avr_public_demo_call_events(visitor_hash, created_at DESC);

CREATE INDEX avr_stripe_dispute_cases_customer_idx ON avr_stripe_dispute_cases(customer_id,status,created_at DESC);

CREATE TRIGGER avr_billing_consent_no_delete
  BEFORE DELETE ON avr_billing_consent_events
  BEGIN SELECT RAISE(ABORT, 'billing consent evidence is append-only'); END;

CREATE TRIGGER avr_billing_consent_no_update
  BEFORE UPDATE ON avr_billing_consent_events
  BEGIN SELECT RAISE(ABORT, 'billing consent evidence is append-only'); END;

CREATE TRIGGER avr_checkout_evidence_no_delete BEFORE DELETE ON avr_checkout_evidence_events BEGIN SELECT RAISE(ABORT, 'checkout evidence is append-only'); END;

CREATE TRIGGER avr_checkout_evidence_no_update BEFORE UPDATE ON avr_checkout_evidence_events BEGIN SELECT RAISE(ABORT, 'checkout evidence is append-only'); END;

CREATE TRIGGER avr_included_minute_ledger_no_delete
  BEFORE DELETE ON avr_included_minute_ledger
  BEGIN SELECT RAISE(ABORT,'included-minute ledger is append-only'); END;

CREATE TRIGGER avr_included_minute_ledger_no_update
  BEFORE UPDATE ON avr_included_minute_ledger
  BEGIN SELECT RAISE(ABORT,'included-minute ledger is append-only'); END;

CREATE TRIGGER avr_minute_ledger_no_delete
  BEFORE DELETE ON avr_minute_ledger
  BEGIN SELECT RAISE(ABORT, 'minute ledger is append-only'); END;

CREATE TRIGGER avr_minute_ledger_no_update
  BEFORE UPDATE ON avr_minute_ledger
  BEGIN SELECT RAISE(ABORT, 'minute ledger is append-only'); END;

-- Customer-initiated account lifecycle requests. This queue records cancellation/deletion
-- intent without deleting legally retained financial evidence or orphaning provider resources.
CREATE TABLE IF NOT EXISTS avr_account_lifecycle_requests (
  request_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  clerk_user_id TEXT NOT NULL,
  request_type TEXT NOT NULL CHECK(request_type IN ('membership_cancel','account_deletion')),
  status TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','processing','completed','rejected','needs_review')),
  requested_email TEXT NOT NULL,
  provider_action_json TEXT NOT NULL DEFAULT '{}',
  retention_notice TEXT,
  fulfillment_evidence TEXT,
  idempotency_key TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  completed_at TEXT
);
CREATE INDEX IF NOT EXISTS avr_account_lifecycle_customer_idx
  ON avr_account_lifecycle_requests(customer_id,created_at DESC);
CREATE UNIQUE INDEX IF NOT EXISTS avr_account_lifecycle_one_open_request_idx
  ON avr_account_lifecycle_requests(customer_id,request_type)
  WHERE status IN ('pending','processing','needs_review');
