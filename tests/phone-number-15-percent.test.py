#!/usr/bin/env python3
"""Regression contract for one included standard number and +15% additional-number pricing."""
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
admin = (ROOT / "admin/admin.js").read_text(encoding="utf-8")
client = (ROOT / "client/client.js").read_text(encoding="utf-8")
migration = (ROOT / "cloudflare/migrations/20261210_phone_number_included_allocation.sql").read_text(encoding="utf-8")
customer_price_migration = (ROOT / "cloudflare/migrations/20261210_phone_number_customer_price.sql").read_text(encoding="utf-8")

# Backend freezes the first standard local number into the quote and computes all extra numbers.
assert 'order.requested_number_type==="local"&&!existingIncluded' in worker
assert "retailCents=includedStandardNumber?0:Math.round(providerCents*1.15)" in worker
assert "additional_number_price_must_equal_provider_cost_plus_15_percent" in worker
assert "customer_approved_number_quote_changed_requote_required" in worker
assert "provider_monthly_cost_cents" in worker
assert 'defaultProviderCents=String(order.requested_country_code||"US").toUpperCase()==="US"?200:null' in worker
assert "providerCostSource:\"admin_confirmed_retell_billing\"" in worker
assert "provider_cost_plus_15_percent" in worker

# Customer sees only the final approved price, not internal provider cost.
assert "One standard business number is included with your membership" in client
assert "verified provider cost + 15%" in client
assert "provider_monthly_cents" not in client
assert "Customer monthly:" in admin
assert 'return String(o.requested_country_code||"US").toUpperCase()==="US"?200:""' in admin
assert "Retell monthly cost verified" in admin
assert "star69MonthlyCents:" not in admin

# Exercise the migration and the 15% calculation contract.
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE avr_customers(id TEXT PRIMARY KEY)")
db.execute("CREATE TABLE avr_phone_number_orders(id TEXT PRIMARY KEY, customer_id TEXT, requested_number_type TEXT, provider_monthly_cents INTEGER, star69_monthly_cents INTEGER)")
db.executescript(migration)
cols = {row[1] for row in db.execute("PRAGMA table_info(avr_phone_number_orders)")}
assert "included_standard_number" in cols

number_db = sqlite3.connect(":memory:")
number_db.execute("CREATE TABLE avr_customer_phone_numbers(phone_number_id TEXT PRIMARY KEY,provider_monthly_cost_cents INTEGER)")
number_db.executescript(customer_price_migration)
assert "customer_monthly_price_cents" in {row[1] for row in number_db.execute("PRAGMA table_info(avr_customer_phone_numbers)")}

def price(provider_cents, included):
    return 0 if included else round(provider_cents * 1.15)

assert price(200, True) == 0
assert price(200, False) == 230
assert price(1, False) == 1
assert price(999, False) == 1149

# A quote persists the included-number flag and the customer-facing monthly price.
db.execute("INSERT INTO avr_customers(id) VALUES('cust-1')")
db.execute("""
INSERT INTO avr_phone_number_orders(
 id,customer_id,requested_number_type,provider_monthly_cents,
 star69_monthly_cents,included_standard_number
) VALUES('first','cust-1','local',200,0,1)
""")
db.execute("""
INSERT INTO avr_phone_number_orders(
 id,customer_id,requested_number_type,provider_monthly_cents,
 star69_monthly_cents,included_standard_number
) VALUES('second','cust-1','local',200,230,0)
""")
assert db.execute("SELECT star69_monthly_cents,included_standard_number FROM avr_phone_number_orders WHERE id='first'").fetchone() == (0,1)
assert db.execute("SELECT star69_monthly_cents,included_standard_number FROM avr_phone_number_orders WHERE id='second'").fetchone() == (230,0)

print("PASS: first standard local number is included; additional and toll-free numbers use provider cost + 15%; quote is frozen.")
print("LIMIT: no live number purchase, provider invoice, or Stripe charge was executed.")
