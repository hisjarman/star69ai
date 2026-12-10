#!/usr/bin/env python3
"""Exercises the additive Stripe active-service clock migration on the staging schema snapshot.

Uses in-memory SQLite only. It does not connect to Cloudflare D1 or apply any migration remotely.
"""
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = json.loads((ROOT / "cloudflare/staging-schema.json").read_text(encoding="utf-8"))
MIGRATION = (ROOT / "cloudflare/migrations/20261210_stripe_active_service_clock.sql").read_text(encoding="utf-8")


def seed_required_row(db, table, overrides):
    info = db.execute(f"PRAGMA table_info({table})").fetchall()
    values = dict(overrides)
    for _, name, kind, notnull, default, primary_key in info:
        if name in values or not notnull or default is not None or primary_key:
            continue
        if name.endswith("_at"):
            values[name] = "2026-12-10T00:00:00Z"
        elif name.endswith("_json"):
            values[name] = "{}"
        elif name in ("currency",):
            values[name] = "usd"
        elif name in ("interval_unit",):
            values[name] = "month"
        elif name in ("interval_count", "version"):
            values[name] = 1
        elif name in ("amount_cents",):
            values[name] = 4900
        elif name in ("minutes_granted",):
            values[name] = 200
        elif name in ("is_public", "commissionable", "cancel_at_period_end"):
            values[name] = 0
        elif name in ("sort_order",):
            values[name] = 1
        elif kind.upper().startswith("INT"):
            values[name] = 0
        else:
            values[name] = "fixture-" + name
    columns = list(values)
    marks = ",".join("?" for _ in columns)
    db.execute(
        f"INSERT INTO {table} ({','.join(columns)}) VALUES ({marks})",
        [values[k] for k in columns],
    )


def fresh_db():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("PRAGMA foreign_keys = ON")
    for obj in SNAPSHOT["objects"]:
        db.execute(obj["sql"])
    seed_required_row(db, "avr_customers", {
        "id": "customer-fixture",
        "business_name": "Fixture Business",
        "contact_name": "Test Contact",
        "email": "billing-fixture@example.com",
        "phone": "+15555550123",
        "status": "active",
    })
    seed_required_row(db, "avr_billing_catalog", {
        "catalog_key": "membership_fixture",
        "item_type": "membership",
        "display_name": "Apollo · Launch",
        "description": "Fixture plan",
        "billing_type": "recurring",
        "amount_cents": 4900,
        "currency": "usd",
        "interval_unit": "month",
        "interval_count": 1,
        "minutes_granted": 200,
        "entitlement_key": "membership",
        "stripe_product_id": "prod_fixture",
        "stripe_price_id": "price_fixture",
        "status": "active",
        "is_public": 1,
        "commissionable": 0,
        "sort_order": 1,
        "version": 1,
        "metadata_json": "{}",
    })
    seed_required_row(db, "avr_customer_memberships", {
        "membership_id": "membership-fixture",
        "customer_id": "customer-fixture",
        "membership_key": "membership_fixture",
        "status": "active",
        "stripe_customer_id": "cus_fixture",
        "stripe_subscription_id": "sub_fixture",
        "stripe_price_id": "price_fixture",
        "amount_cents": 4900,
        "currency": "usd",
        "interval_unit": "month",
        "interval_count": 1,
        "current_period_start": "2026-12-10T00:00:00Z",
        "current_period_end": "2027-01-09T00:00:00Z",
    })
    return db


db = fresh_db()
before_catalog = db.execute(
    "SELECT stripe_product_id,stripe_price_id,status,is_public FROM avr_billing_catalog WHERE catalog_key='membership_fixture'"
).fetchone()
before_membership = db.execute(
    "SELECT stripe_customer_id,stripe_subscription_id,stripe_price_id,status FROM avr_customer_memberships WHERE membership_id='membership-fixture'"
).fetchone()

db.executescript("BEGIN;\n" + MIGRATION + "\nCOMMIT;")

columns = {row[1] for row in db.execute("PRAGMA table_info(avr_customer_memberships)")}
assert {
    "active_seconds_remaining",
    "active_clock_started_at",
    "service_activated_at",
    "service_paused_at",
    "next_active_renewal_due_at",
    "last_successful_renewal_at",
    "pause_count",
}.issubset(columns)

assert db.execute(
    "SELECT stripe_product_id,stripe_price_id,status,is_public FROM avr_billing_catalog WHERE catalog_key='membership_fixture'"
).fetchone() == before_catalog
assert db.execute(
    "SELECT stripe_customer_id,stripe_subscription_id,stripe_price_id,status FROM avr_customer_memberships WHERE membership_id='membership-fixture'"
).fetchone() == before_membership
assert db.execute("PRAGMA foreign_key_check").fetchall() == []

db.execute(
    "INSERT INTO avr_stripe_membership_cycles(cycle_id,customer_id,membership_id,stripe_subscription_id,stripe_invoice_id,cycle_number,amount_cents,cycle_started_at,cycle_due_at,paid_at,status) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
    ("cycle-1","customer-fixture","membership-fixture","sub_fixture","in_fixture",1,4900,"2026-12-10T00:00:00Z","2027-01-09T00:00:00Z","2026-12-10T00:00:00Z","paid"),
)
try:
    db.execute(
        "INSERT INTO avr_stripe_membership_cycles(cycle_id,customer_id,membership_id,stripe_subscription_id,stripe_invoice_id,cycle_number,amount_cents,cycle_started_at,cycle_due_at,paid_at,status) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
        ("cycle-duplicate","customer-fixture","membership-fixture","sub_fixture","in_fixture",2,4900,"2027-01-09T00:00:00Z","2027-02-08T00:00:00Z","2027-01-09T00:00:00Z","paid"),
    )
except sqlite3.IntegrityError:
    pass
else:
    raise AssertionError("duplicate Stripe invoice ID must be rejected")

try:
    db.execute("UPDATE avr_customer_memberships SET active_seconds_remaining=-1 WHERE membership_id='membership-fixture'")
except sqlite3.IntegrityError:
    pass
else:
    raise AssertionError("negative active seconds must be rejected")

assert db.execute("PRAGMA foreign_key_check").fetchall() == []
print("PASS: additive migration preserves Stripe catalog/membership records, adds active-clock fields, enforces invoice idempotency, and preserves foreign-key integrity.")
print("LIMIT: in-memory SQLite against the staging schema snapshot; not executed on Cloudflare D1.")
