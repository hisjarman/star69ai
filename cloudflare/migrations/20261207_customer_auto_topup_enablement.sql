-- Activate the existing customer-controlled automatic minute top-up schema.
-- Safe to apply where the original draft foundation already created these tables.
CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_settings (
 customer_id TEXT PRIMARY KEY REFERENCES avr_customers(id) ON DELETE RESTRICT,
 enabled INTEGER NOT NULL DEFAULT 0 CHECK(enabled IN (0,1)),
 catalog_key TEXT REFERENCES avr_billing_catalog(catalog_key),
 threshold_minutes INTEGER NOT NULL DEFAULT 50 CHECK(threshold_minutes BETWEEN 1 AND 600),
 monthly_limit_cents INTEGER NOT NULL DEFAULT 0 CHECK(monthly_limit_cents>=0),
 current_month_key TEXT,
 current_month_spent_cents INTEGER NOT NULL DEFAULT 0 CHECK(current_month_spent_cents>=0),
 bonus_percent INTEGER NOT NULL DEFAULT 10 CHECK(bonus_percent=10),
 consent_version TEXT,
 consented_at TEXT,
 last_attempt_at TEXT,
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

CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_events (
 event_id TEXT PRIMARY KEY,
 customer_id TEXT NOT NULL REFERENCES avr_customers(id) ON DELETE RESTRICT,
 event_type TEXT NOT NULL CHECK(event_type IN ('enabled','disabled','settings_updated','charge_failed','charge_succeeded')),
 terms_version TEXT,
 actor_type TEXT NOT NULL CHECK(actor_type IN ('customer','admin','system')),
 actor_id TEXT,
 request_reference TEXT,
 payload_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS avr_customer_auto_topup_events_customer_idx
 ON avr_customer_auto_topup_events(customer_id,created_at DESC);

CREATE TRIGGER IF NOT EXISTS avr_customer_auto_topup_events_no_update
 BEFORE UPDATE ON avr_customer_auto_topup_events
 BEGIN SELECT RAISE(ABORT, 'automatic top-up consent events are append-only'); END;
CREATE TRIGGER IF NOT EXISTS avr_customer_auto_topup_events_no_delete
 BEFORE DELETE ON avr_customer_auto_topup_events
 BEGIN SELECT RAISE(ABORT, 'automatic top-up consent events are append-only'); END;
