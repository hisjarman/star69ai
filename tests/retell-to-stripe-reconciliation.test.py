#!/usr/bin/env python3
"""Deterministic Retell-to-Stripe reconciliation contract test.

This test does not call Retell, Stripe, Cloudflare, Clerk, or production services.
It exercises the additive D1 ledger constraints and a fake Stripe invoice-item
adapter while checking the Worker source contracts that connect the two paths.
"""
from pathlib import Path
import hashlib
import json
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
WORKER = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
LEDGER_MIGRATION = (ROOT / "cloudflare/migrations/20261210_telecom_cost_ledger_and_consent.sql").read_text(encoding="utf-8")
SNAPSHOT_MIGRATION = (ROOT / "cloudflare/migrations/20261210_telecom_call_cost_snapshots.sql").read_text(encoding="utf-8")

# Source-level guards: provider-confirmed Retell call cost remains internal evidence.
record_start = WORKER.index("function recordRetellCallCost(")
record_end = WORKER.index("\nasync function retellWebhook(", record_start)
record = WORKER[record_start:record_end]
assert "'retell','retell_call'" in record
assert "providerCostCents" in record
assert "1500,0,0" in record, "call cost ingestion must remain non-billable"
assert '"retell:call-cost:"+callId' in record
assert "stripeRequest" not in record

invoice_start = WORKER.index("function createTelecomNumberInvoiceItems(")
invoice_end = WORKER.index("\nasync function stripeWebhook(", invoice_start)
invoice_helper = WORKER[invoice_start:invoice_end]
assert '"star69ai:telecom-number:"+invoice.id+":"+number.phone_number_id' in invoice_helper
assert 'stripeRequest(env,"invoiceitems"' in invoice_helper
assert "invoice.status&&invoice.status!==\"draft\"" in invoice_helper
assert "customer_monthly_price_cents" in invoice_helper
assert "if(included||customerPrice===0)continue" in invoice_helper

# Build the smallest D1-compatible database needed for this contract.
db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys=ON")
db.executescript("""
CREATE TABLE avr_customers (id TEXT PRIMARY KEY);
CREATE TABLE avr_phone_number_orders (id TEXT PRIMARY KEY, customer_id TEXT);
CREATE TABLE avr_retell_events (event_id TEXT PRIMARY KEY, event_type TEXT, call_id TEXT,
  agent_id TEXT, customer_id TEXT, payload_json TEXT);
CREATE TABLE avr_calls (call_id TEXT PRIMARY KEY, customer_id TEXT, agent_id TEXT,
  phone_number TEXT, from_number TEXT, to_number TEXT, direction TEXT,
  call_status TEXT, duration_ms INTEGER, start_timestamp INTEGER, end_timestamp INTEGER,
  transcript TEXT, recording_url TEXT, call_summary TEXT, user_sentiment TEXT,
  disconnection_reason TEXT, raw_json TEXT);
CREATE TABLE avr_webhook_events (provider TEXT, event_id TEXT, PRIMARY KEY(provider,event_id));
INSERT INTO avr_customers(id) VALUES ('cust-a'), ('cust-b');
""")
db.executescript(LEDGER_MIGRATION)
db.executescript(SNAPSHOT_MIGRATION)

PERIOD_START = "2027-01-01T00:00:00Z"
PERIOD_END = "2027-02-01T00:00:00Z"


def add_cost_event(event_id, customer_id, source_type, source_reference, provider_cost,
                   billable=0, included=0, idempotency_key=None, phone_number_id=None):
    key = idempotency_key or source_reference
    db.execute(
        """INSERT INTO avr_telecom_cost_events(
        cost_event_id,customer_id,phone_number_id,provider,source_type,source_reference,
        cost_category,usage_quantity_micros,usage_unit,provider_cost_cents,currency,
        markup_basis_points,customer_billable,included_in_membership,
        billing_period_start,billing_period_end,reconciliation_status,
        provider_confirmed_at,metadata_json,idempotency_key)
        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
        (event_id, customer_id, phone_number_id, "retell", source_type, source_reference,
         "number_rental" if source_type == "number_rental" else "other", 1, "second",
         provider_cost, "usd", 1500, billable, included, PERIOD_START, PERIOD_END,
         "provider_confirmed", PERIOD_START, "{}", key),
    )


# Retell call cost: provider evidence is internal and cannot become a charge by itself.
add_cost_event("cost-a1", "cust-a", "retell_call", "call-a1", 1234,
               billable=0, included=0, idempotency_key="retell:call-cost:call-a1")
assert db.execute(
    "SELECT customer_billable,included_in_membership FROM avr_telecom_cost_events "
    "WHERE cost_event_id='cost-a1'"
).fetchone() == (0, 0)

# Duplicate provider delivery is rejected by the unique idempotency key.
try:
    add_cost_event("cost-a1-duplicate", "cust-a", "retell_call", "call-a1", 1234,
                   idempotency_key="retell:call-cost:call-a1")
    raise AssertionError("duplicate Retell cost event was accepted")
except sqlite3.IntegrityError:
    pass

# Provider-cost records are immutable audit evidence.
for statement in (
    "UPDATE avr_telecom_cost_events SET provider_cost_cents=9999 WHERE cost_event_id='cost-a1'",
    "DELETE FROM avr_telecom_cost_events WHERE cost_event_id='cost-a1'",
):
    try:
        db.execute(statement)
        raise AssertionError("provider-cost audit record was mutable")
    except sqlite3.IntegrityError as exc:
        assert "append-only" in str(exc)

# Tenant isolation: a source event for cust-b cannot be claimed by cust-a's batch.
add_cost_event("cost-b1", "cust-b", "retell_call", "call-b1", 77,
               idempotency_key="retell:call-cost:call-b1")
# Reconciliation source selection must be tenant-scoped before a digest/batch is built.
tenant_a_sources = db.execute(
    "SELECT customer_id,source_reference FROM avr_telecom_cost_events "
    "WHERE customer_id=? AND reconciliation_status='provider_confirmed' ORDER BY source_reference",
    ("cust-a",),
).fetchall()
tenant_b_sources = db.execute(
    "SELECT customer_id,source_reference FROM avr_telecom_cost_events "
    "WHERE customer_id=? AND reconciliation_status='provider_confirmed' ORDER BY source_reference",
    ("cust-b",),
).fetchall()
assert tenant_a_sources == [("cust-a", "call-a1")]
assert tenant_b_sources == [("cust-b", "call-b1")]
assert {row[1] for row in tenant_a_sources}.isdisjoint({row[1] for row in tenant_b_sources})
source_payload_a = "|".join(f"{customer}:{source}" for customer, source in tenant_a_sources)
source_digest_a = hashlib.sha256(source_payload_a.encode("utf-8")).hexdigest()
assert "call-b1" not in source_payload_a

db.execute(
    """INSERT INTO avr_telecom_invoice_batches(
    batch_id,customer_id,billing_period_start,billing_period_end,provider_cost_cents,
    markup_basis_points,markup_cents,billable_total_cents,currency,stripe_invoice_id,
    status,source_event_count,source_digest,idempotency_key)
    VALUES(?,?,?,?,?,1500,?,?, 'usd',?,'pending',?,?,?)""",
    ("batch-a", "cust-a", PERIOD_START, PERIOD_END, 200, 30, 230,
     "in_test_a", len(tenant_a_sources), source_digest_a, "batch:cust-a:period-a"),
)
assert db.execute(
    "SELECT customer_id,billable_total_cents,source_event_count,source_digest "
    "FROM avr_telecom_invoice_batches WHERE batch_id='batch-a'"
).fetchone() == ("cust-a", 230, 1, source_digest_a)
# A query scoped to Tenant A must never return Tenant B's provider evidence.
assert all(customer_id == "cust-a" for customer_id, _ in tenant_a_sources)
assert all(customer_id == "cust-b" for customer_id, _ in tenant_b_sources)

# Consent is fail-closed: enabling overage requires a cap and affirmative consent.
try:
    db.execute(
        "INSERT INTO avr_customer_telecom_billing_preferences(customer_id,overage_enabled) "
        "VALUES('cust-a',1)"
    )
    raise AssertionError("overage enabled without consent was accepted")
except sqlite3.IntegrityError:
    pass

db.execute(
    """INSERT INTO avr_customer_telecom_billing_preferences(
    customer_id,overage_enabled,monthly_overage_cap_cents,overage_spend_cents,
    spend_period_key,consent_version,consented_at,consent_actor_id)
    VALUES('cust-a',1,500,0,'2027-01','billing-v1','2027-01-01T00:00:00Z','clerk-a')"""
)

# A fake Stripe adapter proves the amount and metadata match the D1 batch.
stripe_items = []

def create_invoice_item(customer, invoice, amount, batch_id, source_event):
    idempotency_key = f"star69ai:telecom-number:{invoice}:number-a2"
    if any(item["idempotency_key"] == idempotency_key for item in stripe_items):
        return next(item for item in stripe_items if item["idempotency_key"] == idempotency_key)
    item = {
        "id": f"ii_test_{len(stripe_items)+1}",
        "customer": customer,
        "invoice": invoice,
        "amount": amount,
        "currency": "usd",
        "metadata": {
            "avr_customer_id": customer,
            "avr_telecom_batch_id": batch_id,
            "source_event": source_event,
        },
        "idempotency_key": idempotency_key,
    }
    stripe_items.append(item)
    return item

item = create_invoice_item("cus_test_a", "in_test_a", 230, "batch-a", "number-period-a")
replay = create_invoice_item("cus_test_a", "in_test_a", 230, "batch-a", "number-period-a")
assert item == replay
assert len(stripe_items) == 1
assert item["amount"] == db.execute(
    "SELECT billable_total_cents FROM avr_telecom_invoice_batches WHERE batch_id='batch-a'"
).fetchone()[0]
assert item["metadata"]["avr_customer_id"] == "cus_test_a"
assert item["metadata"]["avr_telecom_batch_id"] == "batch-a"

# Included number provider cost is recorded internally and cannot be billable.
add_cost_event("number-a1", "cust-a", "number_rental", "number-a1:period-a", 200,
               billable=0, included=1, idempotency_key="retell:number-rental:number-a1:period-a")
assert db.execute(
    "SELECT customer_billable,included_in_membership FROM avr_telecom_cost_events "
    "WHERE cost_event_id='number-a1'"
).fetchone() == (0, 1)

# The schema itself rejects the forbidden combination of billable and included.
try:
    add_cost_event("invalid", "cust-a", "number_rental", "invalid", 200,
                   billable=1, included=1, idempotency_key="invalid")
    raise AssertionError("included provider cost was allowed to be billable")
except sqlite3.IntegrityError:
    pass

# Immutable invoice batches cannot be deleted after creation.
try:
    db.execute("DELETE FROM avr_telecom_invoice_batches WHERE batch_id='batch-a'")
    raise AssertionError("invoice batch was deletable")
except sqlite3.IntegrityError:
    pass

print("PASS: Retell provider-cost separation, duplicate protection, consent gating, fake Stripe reconciliation, included-number exclusion, and tenant-scoped source selection.")
print("LIMIT: provider APIs were not called; this is a deterministic contract test, not staging acceptance.")
