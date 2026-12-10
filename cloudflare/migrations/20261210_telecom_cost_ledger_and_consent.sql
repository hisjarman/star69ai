-- Star69AI variable telecom cost accounting and consent controls.
-- Additive only. Do not apply to production until staging acceptance tests pass.
-- Provider costs are stored as actual cost; customer billable amounts are derived
-- as cost + 15% markup (1500 basis points). Never store estimates as actuals.

CREATE TABLE IF NOT EXISTS avr_customer_phone_numbers (
  phone_number_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  provider TEXT NOT NULL,
  provider_number_id TEXT NOT NULL,
  e164_number TEXT NOT NULL,
  number_kind TEXT NOT NULL DEFAULT 'standard'
    CHECK(number_kind IN ('standard','local','toll_free','premium','ported','other')),
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK(status IN ('pending','active','suspended','release_pending','released','failed')),
  is_included_standard_number INTEGER NOT NULL DEFAULT 0
    CHECK(is_included_standard_number IN (0,1)),
  provider_monthly_cost_cents INTEGER CHECK(provider_monthly_cost_cents IS NULL OR provider_monthly_cost_cents >= 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  assigned_at TEXT,
  released_at TEXT,
  last_provider_reconciled_at TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  UNIQUE(provider, provider_number_id),
  UNIQUE(e164_number, status)
);
CREATE INDEX IF NOT EXISTS avr_customer_phone_numbers_customer_idx
  ON avr_customer_phone_numbers(customer_id,status,created_at DESC);
CREATE INDEX IF NOT EXISTS avr_customer_phone_numbers_provider_reconcile_idx
  ON avr_customer_phone_numbers(provider,last_provider_reconciled_at,status);

-- One standard business number is included with every paid membership.
-- Its provider cost is recorded for internal profitability but is NOT charged
-- again as a separate customer line item. Additional numbers are separately
-- billable at verified provider cost + 15%, subject to customer approval.
CREATE TABLE IF NOT EXISTS avr_telecom_cost_events (
  cost_event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  phone_number_id TEXT REFERENCES avr_customer_phone_numbers(phone_number_id) ON DELETE RESTRICT,
  provider TEXT NOT NULL,
  source_type TEXT NOT NULL
    CHECK(source_type IN ('retell_call','provider_invoice','number_rental','carrier_usage','carrier_fee','model_usage','other')),
  source_reference TEXT NOT NULL,
  cost_category TEXT NOT NULL
    CHECK(cost_category IN ('number_rental','voice_infrastructure','telephony','ai_model','carrier','other')),
  usage_quantity_micros INTEGER,
  usage_unit TEXT,
  provider_cost_cents INTEGER NOT NULL CHECK(provider_cost_cents >= 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  markup_basis_points INTEGER NOT NULL DEFAULT 1500 CHECK(markup_basis_points=1500),
  customer_billable INTEGER NOT NULL DEFAULT 0 CHECK(customer_billable IN (0,1)),
  included_in_membership INTEGER NOT NULL DEFAULT 0 CHECK(included_in_membership IN (0,1)),
  billing_period_start TEXT NOT NULL,
  billing_period_end TEXT NOT NULL,
  reconciliation_status TEXT NOT NULL DEFAULT 'estimated'
    CHECK(reconciliation_status IN ('estimated','provider_confirmed','disputed','void')),
  provider_confirmed_at TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  idempotency_key TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(billing_period_end > billing_period_start),
  CHECK(NOT (customer_billable=1 AND included_in_membership=1))
);
CREATE INDEX IF NOT EXISTS avr_telecom_cost_events_customer_period_idx
  ON avr_telecom_cost_events(customer_id,billing_period_start,billing_period_end,reconciliation_status);
CREATE INDEX IF NOT EXISTS avr_telecom_cost_events_number_period_idx
  ON avr_telecom_cost_events(phone_number_id,billing_period_start);
CREATE INDEX IF NOT EXISTS avr_telecom_cost_events_provider_source_idx
  ON avr_telecom_cost_events(provider,source_type,source_reference);

CREATE TRIGGER IF NOT EXISTS avr_telecom_cost_events_no_update
  BEFORE UPDATE ON avr_telecom_cost_events
  BEGIN SELECT RAISE(ABORT,'telecom cost events are append-only; add a correcting event'); END;
CREATE TRIGGER IF NOT EXISTS avr_telecom_cost_events_no_delete
  BEFORE DELETE ON avr_telecom_cost_events
  BEGIN SELECT RAISE(ABORT,'telecom cost events are append-only'); END;

-- Customer opt-in is explicit. Default is manual top-up / no post-allowance
-- metered billing. Spending cap is a hard monthly ceiling for authorized overage.
CREATE TABLE IF NOT EXISTS avr_customer_telecom_billing_preferences (
  customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,
  overage_enabled INTEGER NOT NULL DEFAULT 0 CHECK(overage_enabled IN (0,1)),
  monthly_overage_cap_cents INTEGER NOT NULL DEFAULT 0 CHECK(monthly_overage_cap_cents >= 0),
  overage_spend_cents INTEGER NOT NULL DEFAULT 0 CHECK(overage_spend_cents >= 0),
  spend_period_key TEXT,
  consent_version TEXT,
  consented_at TEXT,
  consent_actor_id TEXT,
  fallback_mode TEXT NOT NULL DEFAULT 'customer_configured'
    CHECK(fallback_mode IN ('customer_configured','forwarding','voicemail','disable_new_calls')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(overage_enabled=0 OR
    (monthly_overage_cap_cents>0 AND consent_version IS NOT NULL AND consented_at IS NOT NULL))
);

-- A billing-period invoice batch is created only from provider-confirmed,
-- eligible cost events. A batch is immutable once submitted to Stripe.
CREATE TABLE IF NOT EXISTS avr_telecom_invoice_batches (
  batch_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  billing_period_start TEXT NOT NULL,
  billing_period_end TEXT NOT NULL,
  provider_cost_cents INTEGER NOT NULL CHECK(provider_cost_cents >= 0),
  markup_basis_points INTEGER NOT NULL DEFAULT 1500 CHECK(markup_basis_points=1500),
  markup_cents INTEGER NOT NULL CHECK(markup_cents >= 0),
  billable_total_cents INTEGER NOT NULL CHECK(billable_total_cents=provider_cost_cents+markup_cents),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  stripe_invoice_id TEXT,
  stripe_invoice_item_id TEXT,
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK(status IN ('pending','ready','submitted','paid','void','failed')),
  source_event_count INTEGER NOT NULL CHECK(source_event_count >= 0),
  source_digest TEXT NOT NULL,
  idempotency_key TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  submitted_at TEXT,
  paid_at TEXT,
  UNIQUE(customer_id,billing_period_start,billing_period_end,source_digest)
);
CREATE INDEX IF NOT EXISTS avr_telecom_invoice_batches_customer_idx
  ON avr_telecom_invoice_batches(customer_id,billing_period_start DESC,status);
CREATE UNIQUE INDEX IF NOT EXISTS avr_telecom_invoice_batches_stripe_item_idx
  ON avr_telecom_invoice_batches(stripe_invoice_item_id)
  WHERE stripe_invoice_item_id IS NOT NULL;

CREATE TRIGGER IF NOT EXISTS avr_telecom_invoice_batches_no_delete
  BEFORE DELETE ON avr_telecom_invoice_batches
  BEGIN SELECT RAISE(ABORT,'telecom invoice batches are retained for audit'); END;


-- Immutable Retell call-cost snapshots. Retell reports combined_cost in cents.
-- A transferred call's call_ended/call_analyzed snapshot is provisional: the
-- transfer leg may continue accruing telephony charges. transfer_ended provides
-- the later cumulative call_cost snapshot. Reconciliation must use the latest
-- provider snapshot for a call, never sum snapshots from the same call.
CREATE TABLE IF NOT EXISTS avr_telecom_call_cost_snapshots (
  snapshot_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  call_id TEXT NOT NULL,
  agent_id TEXT,
  phone_number TEXT,
  provider TEXT NOT NULL DEFAULT 'retell' CHECK(provider='retell'),
  event_type TEXT NOT NULL
    CHECK(event_type IN ('call_ended','call_analyzed','transfer_ended')),
  provider_cost_cents INTEGER NOT NULL CHECK(provider_cost_cents >= 0),
  provider_cost_micros INTEGER NOT NULL CHECK(provider_cost_micros >= 0),
  total_duration_seconds REAL CHECK(total_duration_seconds IS NULL OR total_duration_seconds >= 0),
  transfer_end_timestamp INTEGER,
  snapshot_stage TEXT NOT NULL CHECK(snapshot_stage IN ('provisional','final')),
  product_costs_json TEXT NOT NULL DEFAULT '[]',
  source_event_key TEXT NOT NULL UNIQUE,
  idempotency_key TEXT NOT NULL UNIQUE,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  received_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_telecom_call_cost_snapshots_customer_call_idx
  ON avr_telecom_call_cost_snapshots(customer_id,call_id,received_at DESC);
CREATE INDEX IF NOT EXISTS avr_telecom_call_cost_snapshots_call_latest_idx
  ON avr_telecom_call_cost_snapshots(call_id,received_at DESC);

CREATE TRIGGER IF NOT EXISTS avr_telecom_call_cost_snapshots_no_update
  BEFORE UPDATE ON avr_telecom_call_cost_snapshots
  BEGIN SELECT RAISE(ABORT,'Retell cost snapshots are append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_telecom_call_cost_snapshots_no_delete
  BEFORE DELETE ON avr_telecom_call_cost_snapshots
  BEGIN SELECT RAISE(ABORT,'Retell cost snapshots are retained for audit'); END;
