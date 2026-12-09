#!/usr/bin/env python3
"""Schema regression test for the PayPal-only billing migration."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare/migrations/20261208_paypal_only_billing.sql"

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys=ON")
db.executescript("""
CREATE TABLE avr_customers(id TEXT PRIMARY KEY);
CREATE TABLE avr_billing_catalog(
 catalog_key TEXT PRIMARY KEY, item_type TEXT NOT NULL, display_name TEXT NOT NULL,
 description TEXT NOT NULL DEFAULT '', billing_type TEXT NOT NULL, amount_cents INTEGER,
 currency TEXT NOT NULL DEFAULT 'usd', interval_unit TEXT, interval_count INTEGER,
 minutes_granted INTEGER NOT NULL DEFAULT 0, entitlement_key TEXT,
 stripe_product_id TEXT, stripe_price_id TEXT, status TEXT NOT NULL DEFAULT 'draft',
 is_public INTEGER NOT NULL DEFAULT 0, commissionable INTEGER NOT NULL DEFAULT 0,
 sort_order INTEGER NOT NULL DEFAULT 0, version INTEGER NOT NULL DEFAULT 1,
 metadata_json TEXT NOT NULL DEFAULT '{}', created_at TEXT NOT NULL, updated_at TEXT NOT NULL
);
INSERT INTO avr_billing_catalog(catalog_key,item_type,display_name,billing_type,amount_cents,interval_unit,interval_count,minutes_granted,stripe_product_id,stripe_price_id,status,is_public,created_at,updated_at)
VALUES('membership_starter','membership','Starter','recurring',9900,'month',1,400,'prod_legacy','price_legacy','active',1,'2026-12-01','2026-12-01');
CREATE TABLE avr_customer_memberships(
 membership_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES avr_customers(id),
 membership_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),
 status TEXT NOT NULL, stripe_customer_id TEXT, stripe_subscription_id TEXT UNIQUE,
 stripe_price_id TEXT, amount_cents INTEGER NOT NULL, currency TEXT NOT NULL DEFAULT 'usd',
 interval_unit TEXT NOT NULL DEFAULT 'month', interval_count INTEGER NOT NULL DEFAULT 1,
 current_period_start TEXT,current_period_end TEXT,cancel_at_period_end INTEGER NOT NULL DEFAULT 0,
 canceled_at TEXT,pause_collection_behavior TEXT,metadata_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT NOT NULL,updated_at TEXT NOT NULL,billing_clock_started_at TEXT,went_live_at TEXT,
 CHECK(status NOT IN ('active','trialing') OR (stripe_customer_id IS NOT NULL AND stripe_subscription_id IS NOT NULL AND stripe_price_id IS NOT NULL))
);
CREATE UNIQUE INDEX avr_customer_memberships_one_current_idx ON avr_customer_memberships(customer_id)
 WHERE status IN ('pending','incomplete','active','trialing','past_due','unpaid','paused');
CREATE INDEX avr_customer_memberships_status_period_idx ON avr_customer_memberships(status,current_period_end);
INSERT INTO avr_customers VALUES('cust-1');\nINSERT INTO avr_customers VALUES('cust-2');
INSERT INTO avr_customer_memberships(membership_id,customer_id,membership_key,status,stripe_customer_id,stripe_subscription_id,stripe_price_id,amount_cents,created_at,updated_at)
VALUES('mem-1','cust-1','membership_starter','active','cus_old','sub_old','price_legacy',9900,'2026-12-01','2026-12-01');
CREATE TABLE avr_included_minute_periods(period_id TEXT PRIMARY KEY, membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT);
CREATE TABLE avr_included_minute_ledger(event_id TEXT PRIMARY KEY, membership_id TEXT NOT NULL REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT);
CREATE TABLE avr_prepaid_membership_terms(term_id TEXT PRIMARY KEY,membership_id TEXT NOT NULL UNIQUE REFERENCES avr_customer_memberships(membership_id) ON DELETE RESTRICT);
CREATE TABLE avr_billing_checkout_intents(
 intent_id TEXT PRIMARY KEY,customer_id TEXT NOT NULL REFERENCES avr_customers(id),
 intent_type TEXT NOT NULL,membership_key TEXT,bundle_key TEXT,bundle_purchase_mode TEXT,
 addon_key TEXT,stripe_checkout_session_id TEXT UNIQUE,idempotency_key TEXT NOT NULL UNIQUE,
 price_snapshot_json TEXT NOT NULL,consent_snapshot_json TEXT NOT NULL,terms_version TEXT NOT NULL,
 status TEXT NOT NULL DEFAULT 'pending',expires_at TEXT,completed_at TEXT,created_at TEXT NOT NULL,updated_at TEXT NOT NULL
);
CREATE TABLE avr_minute_bundle_purchases(
 purchase_id TEXT PRIMARY KEY,customer_id TEXT NOT NULL REFERENCES avr_customers(id),
 catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),purchase_type TEXT NOT NULL,
 stripe_checkout_session_id TEXT,stripe_invoice_id TEXT,stripe_invoice_line_id TEXT,
 stripe_subscription_id TEXT,stripe_subscription_item_id TEXT,stripe_payment_intent_id TEXT,
 source_event_id TEXT,idempotency_key TEXT NOT NULL UNIQUE,minutes_granted INTEGER NOT NULL,
 seconds_granted INTEGER NOT NULL,amount_cents INTEGER NOT NULL,currency TEXT NOT NULL DEFAULT 'usd',
 status TEXT NOT NULL,purchased_at TEXT,refunded_at TEXT,metadata_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT NOT NULL,updated_at TEXT NOT NULL
);
CREATE TABLE avr_customer_auto_topup_attempts(
 attempt_id TEXT PRIMARY KEY,customer_id TEXT NOT NULL REFERENCES avr_customers(id),
 catalog_key TEXT NOT NULL REFERENCES avr_billing_catalog(catalog_key),stripe_payment_intent_id TEXT UNIQUE,
 idempotency_key TEXT NOT NULL UNIQUE,base_minutes INTEGER NOT NULL,bonus_minutes INTEGER NOT NULL,
 total_minutes INTEGER NOT NULL,amount_cents INTEGER NOT NULL,period_key TEXT NOT NULL,status TEXT NOT NULL,
 failure_code TEXT,failure_message TEXT,created_at TEXT NOT NULL,updated_at TEXT NOT NULL
);
""")
db.executescript(MIGRATION.read_text(encoding="utf-8"))
cols = {r[1] for r in db.execute("PRAGMA table_info(avr_customer_memberships)")}
assert {"payment_provider","provider_customer_id","provider_subscription_id","provider_plan_id"} <= cols
legacy = db.execute("SELECT payment_provider,provider_customer_id,provider_subscription_id,provider_plan_id,status FROM avr_customer_memberships WHERE membership_id='mem-1'").fetchone()
assert legacy == ("stripe","cus_old","sub_old","price_legacy","active"), legacy
# A PayPal membership can activate without fake Stripe identifiers.
db.execute("INSERT INTO avr_customer_memberships(membership_id,customer_id,membership_key,status,payment_provider,provider_customer_id,provider_subscription_id,provider_plan_id,amount_cents,created_at,updated_at) VALUES('mem-paypal','cust-2','membership_starter','pending','paypal','payer-1','I-SUB-1','P-PLAN-1',9900,'2026-12-08','2026-12-08')")
db.execute("UPDATE avr_customer_memberships SET status='active' WHERE membership_id='mem-paypal'")
assert db.execute("SELECT status,stripe_customer_id,stripe_subscription_id,stripe_price_id FROM avr_customer_memberships WHERE membership_id='mem-paypal'").fetchone() == ("active",None,None,None)
# Existing child-table foreign keys still resolve to the rebuilt membership table.
db.execute("INSERT INTO avr_included_minute_periods VALUES('period-1','mem-paypal')")
db.execute("INSERT INTO avr_included_minute_ledger VALUES('ledger-1','mem-paypal')")
assert db.execute("PRAGMA foreign_key_check").fetchall() == []

# Keep provider identifiers unique and plan mapping explicit.
try:
 db.execute("UPDATE avr_customer_memberships SET provider_subscription_id='I-SUB-1' WHERE membership_id='mem-1'")
 raise AssertionError("duplicate provider subscription accepted")
except sqlite3.IntegrityError:
 pass
assert {"paypal_product_id","paypal_plan_id"} <= {r[1] for r in db.execute("PRAGMA table_info(avr_billing_catalog)")}
assert {"paypal_order_id","paypal_subscription_id"} <= {r[1] for r in db.execute("PRAGMA table_info(avr_billing_checkout_intents)")}
assert {"paypal_order_id","paypal_capture_id"} <= {r[1] for r in db.execute("PRAGMA table_info(avr_minute_bundle_purchases)")}
assert {"paypal_order_id","paypal_capture_id","paypal_payment_token_id"} <= {r[1] for r in db.execute("PRAGMA table_info(avr_customer_auto_topup_attempts)")}
assert db.execute("SELECT COUNT(*) FROM avr_paypal_plan_catalog").fetchone()[0] == 0
assert db.execute("SELECT COUNT(*) FROM avr_paypal_payment_tokens").fetchone()[0] == 0
assert {"event_id","event_type","status","attempts","processed_at"} <= {r[1] for r in db.execute("PRAGMA table_info(avr_paypal_webhook_events)")}

print("PASS: PayPal provider fields, historical Stripe preservation, active PayPal membership support, plan mapping, and vault-token records.")
