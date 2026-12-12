-- Generic, unit-aware provider capability selection and cost ledger.
-- Additive only. Do not apply to staging/production until reviewed separately.
-- Rates are intentionally unseeded: fetch/verify current provider rates before customer display.
CREATE TABLE IF NOT EXISTS avr_provider_capability_catalog (
  capability_version_id TEXT PRIMARY KEY,
  capability_key TEXT NOT NULL,
  provider TEXT NOT NULL,
  provider_capability_id TEXT NOT NULL,
  display_name TEXT NOT NULL,
  description TEXT NOT NULL,
  billing_unit TEXT NOT NULL CHECK(billing_unit IN
    ('minute','call','dial','message','number_month','knowledge_base_month',
     'concurrency_slot_month','month','other')),
  billing_model TEXT NOT NULL CHECK(billing_model IN
    ('usage','recurring','one_time','tiered','quote')),
  provider_unit_rate_micros INTEGER CHECK(provider_unit_rate_micros IS NULL OR provider_unit_rate_micros >= 0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  included_in_membership INTEGER NOT NULL DEFAULT 0 CHECK(included_in_membership IN (0,1)),
  customer_selectable INTEGER NOT NULL DEFAULT 0 CHECK(customer_selectable IN (0,1)),
  status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft','verified','available','retired')),
  source_url TEXT,
  source_reference TEXT,
  rate_checked_at TEXT,
  effective_from TEXT,
  effective_until TEXT,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(provider_unit_rate_micros IS NULL OR rate_checked_at IS NOT NULL),
  CHECK(status!='available' OR
    (provider_unit_rate_micros IS NOT NULL AND rate_checked_at IS NOT NULL
     AND customer_selectable=1))
);
CREATE INDEX IF NOT EXISTS avr_provider_capability_catalog_lookup_idx
  ON avr_provider_capability_catalog(provider,capability_key,status,effective_from);

CREATE TABLE IF NOT EXISTS avr_customer_provider_capabilities (
  selection_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  capability_version_id TEXT NOT NULL REFERENCES avr_provider_capability_catalog(capability_version_id) ON DELETE RESTRICT,
  enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),
  consent_version TEXT,
  consented_at TEXT,
  consent_actor_id TEXT,
  authorised_provider_unit_rate_micros INTEGER,
  markup_basis_points INTEGER NOT NULL DEFAULT 1500 CHECK(markup_basis_points=1500),
  authorised_customer_unit_rate_micros INTEGER,
  monthly_spending_cap_cents INTEGER NOT NULL DEFAULT 0 CHECK(monthly_spending_cap_cents>=0),
  effective_from TEXT,
  effective_until TEXT,
  idempotency_key TEXT NOT NULL UNIQUE,
  metadata_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  CHECK(enabled=0 OR
    (consent_version IS NOT NULL AND consented_at IS NOT NULL
     AND authorised_provider_unit_rate_micros IS NOT NULL
     AND authorised_customer_unit_rate_micros IS NOT NULL
     AND authorised_customer_unit_rate_micros >= authorised_provider_unit_rate_micros))
);
CREATE INDEX IF NOT EXISTS avr_customer_provider_capabilities_customer_idx
  ON avr_customer_provider_capabilities(customer_id,enabled,effective_from);

CREATE TABLE IF NOT EXISTS avr_provider_usage_cost_events (
  cost_event_id TEXT PRIMARY KEY,
  customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
  selection_id TEXT REFERENCES avr_customer_provider_capabilities(selection_id) ON DELETE RESTRICT,
  capability_version_id TEXT NOT NULL REFERENCES avr_provider_capability_catalog(capability_version_id) ON DELETE RESTRICT,
  provider TEXT NOT NULL,
  source_type TEXT NOT NULL,
  source_reference TEXT NOT NULL,
  quantity_micros INTEGER NOT NULL CHECK(quantity_micros>=0),
  usage_unit TEXT NOT NULL,
  provider_cost_micros INTEGER NOT NULL CHECK(provider_cost_micros>=0),
  currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
  markup_basis_points INTEGER NOT NULL DEFAULT 1500 CHECK(markup_basis_points=1500),
  customer_charge_micros INTEGER NOT NULL CHECK(customer_charge_micros>=0),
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
  CHECK(billing_period_end>billing_period_start),
  CHECK(NOT(customer_billable=1 AND included_in_membership=1)),
  CHECK(customer_billable=0 OR reconciliation_status='provider_confirmed')
);
CREATE INDEX IF NOT EXISTS avr_provider_usage_cost_customer_period_idx
  ON avr_provider_usage_cost_events(customer_id,billing_period_start,billing_period_end,reconciliation_status);
CREATE INDEX IF NOT EXISTS avr_provider_usage_cost_selection_idx
  ON avr_provider_usage_cost_events(selection_id,created_at);

CREATE TRIGGER IF NOT EXISTS avr_provider_usage_cost_events_no_update
  BEFORE UPDATE ON avr_provider_usage_cost_events
  BEGIN SELECT RAISE(ABORT,'provider usage cost events are append-only; add a correcting event'); END;
CREATE TRIGGER IF NOT EXISTS avr_provider_usage_cost_events_no_delete
  BEFORE DELETE ON avr_provider_usage_cost_events
  BEGIN SELECT RAISE(ABORT,'provider usage cost events are append-only'); END;
