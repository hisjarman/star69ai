#!/usr/bin/env python3
"""SQLite and static smoke tests for Retell-only manual phone fulfillment."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare/migrations/20261203_global_phone_marketplace_manual_fulfillment.sql"
WORKER = ROOT / "cloudflare/platform-worker.js"

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE avr_customers(id TEXT PRIMARY KEY);
CREATE TABLE avr_agents(agent_id TEXT PRIMARY KEY, customer_id TEXT);
CREATE TABLE avr_numbers(phone_number TEXT PRIMARY KEY, customer_id TEXT, agent_id TEXT);
""")
db.executescript(MIGRATION.read_text(encoding="utf-8"))

columns = {row[1] for row in db.execute("PRAGMA table_info(avr_phone_number_orders)")}
required = {
    "id", "customer_id", "requested_country_code", "requested_area_code",
    "requested_number_type", "provider_monthly_cents", "star69_monthly_cents",
    "status", "customer_message", "purchased_number", "provider_number_id", "assigned_agent_id",
    "accepted_at", "purchased_at", "activated_at", "billing_confirmed_at", "inbound_test_passed_at",
}
assert required <= columns, required - columns

# Supported request values are bounded; international numbers cannot be claimed by this release.
db.execute("INSERT INTO avr_customers VALUES ('c1')")
db.execute("""INSERT INTO avr_phone_number_orders
(id,customer_id,requested_country_code,requested_number_type,status)
VALUES ('o1','c1','US','local','requested')""")
try:
    db.execute("""INSERT INTO avr_phone_number_orders
    (id,customer_id,requested_country_code,requested_number_type,status)
    VALUES ('o2','c1','US','local','requested')""")
    raise AssertionError("A customer created two simultaneous open requests")
except sqlite3.IntegrityError:
    pass

# Terminal requests permit a later new request.
db.execute("UPDATE avr_phone_number_orders SET status='declined' WHERE id='o1'")
db.execute("""INSERT INTO avr_phone_number_orders
(id,customer_id,requested_country_code,requested_number_type,status)
VALUES ('o3','c1','CA','local','requested')""")

for country, number_type in [("GB", "local"), ("CA", "toll_free"), ("US", "international")]:
    try:
        db.execute("""INSERT INTO avr_phone_number_orders
        (id,customer_id,requested_country_code,requested_number_type,status)
        VALUES (?,?,?,?, 'requested')""", (f"bad-{country}-{number_type}", "c1", country, number_type))
        raise AssertionError(f"Unsupported request accepted: {country}/{number_type}")
    except sqlite3.IntegrityError:
        pass

worker = WORKER.read_text(encoding="utf-8")
checks = [
    "const id=path.match(",
    "customer_approval_required_before_purchase",
    "purchase_must_follow_customer_approval",
    "retell_phone_number_verification_failed",
    "/get-phone-number/",
    '/v2/list-phone-numbers","POST"',
    "confirm_number_rental_billing_before_activation",
    "confirm_successful_inbound_test_before_activation",
    "phone_number_already_assigned_to_another_customer",
    "agent_already_assigned_to_another_customer",
    "sync_and_assign_the_purchased_retell_number_to_this_customer_first",
]
for check in checks:
    assert check in worker, f"Missing worker safety guard: {check}"

print("PASS: phone order schema, one-open-request rule, supported country/type constraints, and worker safety guards.")
