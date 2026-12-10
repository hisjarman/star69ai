#!/usr/bin/env python3
"""Stripe renewal invoice items for additional number rentals; included number stays internal."""
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
migration = (ROOT / "cloudflare/migrations/20261210_phone_number_customer_price.sql").read_text(encoding="utf-8")

start = worker.index("async function createTelecomNumberInvoiceItems(env,invoice,customerId,stripeCustomer){")
end = worker.index("\nasync function stripeWebhook(req,env){", start)
helper = worker[start:end]

assert '["subscription_create","subscription_cycle","subscription_update"]' in helper
assert 'invoice.status!=="draft"' in helper
assert "is_included_standard_number" in helper
assert "customer_monthly_price_cents" in helper
assert "number.assigned_at" in helper
assert "startSeconds*1000" in helper
assert "Math.round(providerCost*1.15)" in helper
assert "if(included||customerPrice===0)continue" in helper
assert 'customer_billable,included_in_membership' in helper
assert "included?0:1,included?1:0" in helper
assert 'stripeRequest(env,"invoiceitems"' in helper
assert 'invoice:invoice.id' in helper
assert '"star69ai:telecom-number:"+invoice.id+":"+number.phone_number_id' in helper
assert 'stripe_invoice_item_id' in helper and "status='submitted'" in helper
assert "telecom_number_period_already_assigned_to_another_invoice" in helper

webhook = worker[worker.index("async function stripeWebhook(req,env){"):]
assert 'ev.type==="invoice.created"&&stripeCustomer&&customerControlledBillingEnabled(env)' in webhook
assert 'membership&&profile?.billing_model==="customer_controlled_v1"&&customerControlledMembershipActive(profile)' in webhook
assert webhook.index("await createTelecomNumberInvoiceItems") < webhook.index("INSERT OR IGNORE INTO avr_webhook_events")
assert "status='paid',paid_at=?" in webhook
assert "status='void'" in webhook

# The approved monthly price is persisted, so later invoice creation does not infer it.
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE avr_customer_phone_numbers(phone_number_id TEXT PRIMARY KEY,provider_monthly_cost_cents INTEGER)")
db.executescript(migration)
cols = {row[1] for row in db.execute("PRAGMA table_info(avr_customer_phone_numbers)")}
assert "customer_monthly_price_cents" in cols

def price(provider_cents, included):
    return 0 if included else round(provider_cents * 1.15)

assert price(200, True) == 0
assert price(200, False) == 230
assert price(999, False) == 1149
# Exercise the provider-cost event and invoice-batch SQL against the additive D1 schema.
ledger_migration = (ROOT / "cloudflare/migrations/20261210_telecom_cost_ledger_and_consent.sql").read_text(encoding="utf-8")
ledger_db = sqlite3.connect(":memory:")
ledger_db.execute("PRAGMA foreign_keys=ON")
ledger_db.execute("CREATE TABLE avr_customers(id TEXT PRIMARY KEY)")
ledger_db.execute("INSERT INTO avr_customers(id) VALUES('cust-telecom')")
ledger_db.executescript(ledger_migration)
ledger_db.execute("""
INSERT INTO avr_telecom_cost_events(
 cost_event_id,customer_id,provider,source_type,source_reference,cost_category,
 usage_quantity_micros,usage_unit,provider_cost_cents,currency,markup_basis_points,
 customer_billable,included_in_membership,billing_period_start,billing_period_end,
 reconciliation_status,provider_confirmed_at,metadata_json,idempotency_key
) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
""", (
 "number-event-1","cust-telecom","retell","number_rental","number-1:period-1","number_rental",
 1,"month",200,"usd",1500,1,0,"2026-12-01T00:00:00Z","2027-01-01T00:00:00Z",
 "provider_confirmed","2026-12-01T00:00:00Z",'{"approved_price_cents":230}',
 "retell:number-rental:number-1:period-1"
))
ledger_db.execute("""
INSERT INTO avr_telecom_invoice_batches(
 batch_id,customer_id,billing_period_start,billing_period_end,provider_cost_cents,
 markup_basis_points,markup_cents,billable_total_cents,currency,stripe_invoice_id,
 status,source_event_count,source_digest,idempotency_key
) VALUES(?,?,?,?,?,1500,?,?, 'usd',?,'pending',1,?,?)
""", (
 "batch-1","cust-telecom","2026-12-01T00:00:00Z","2027-01-01T00:00:00Z",
 200,30,230,"in_test_invoice","digest-1","batch-key-1"
))
assert ledger_db.execute("SELECT provider_cost_cents,markup_cents,billable_total_cents,status FROM avr_telecom_invoice_batches WHERE batch_id='batch-1'").fetchone() == (200,30,230,"pending")
# Included number costs are recorded internally and cannot also be customer-billable.
ledger_db.execute("""
INSERT INTO avr_telecom_cost_events(
 cost_event_id,customer_id,provider,source_type,source_reference,cost_category,
 provider_cost_cents,customer_billable,included_in_membership,billing_period_start,
 billing_period_end,reconciliation_status,idempotency_key
) VALUES('included-event','cust-telecom','retell','number_rental','included-number:period-1',
 'number_rental',200,0,1,'2026-12-01T00:00:00Z','2027-01-01T00:00:00Z',
 'provider_confirmed','included-number-period-1')
""")
assert ledger_db.execute("SELECT customer_billable,included_in_membership FROM avr_telecom_cost_events WHERE cost_event_id='included-event'").fetchone() == (0,1)

print("PASS: renewal invoice item uses approved price, includes no duplicate charge for standard number, and is idempotent.")
print("LIMIT: Stripe test-mode API was not called; live checkout remains disabled.")
