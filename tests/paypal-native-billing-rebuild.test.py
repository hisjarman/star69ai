#!/usr/bin/env python3
"""Executes the PayPal-native billing rebuild migration against the staging schema snapshot.

Covers: guards, foreign-key integrity after the rebuild, canonical seed values, removal of the
Stripe requirement, the new PayPal invariants, atomic abort, and the billing-cycle ledger.
No network, no D1: in-memory SQLite only.
"""
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = json.loads((ROOT / "cloudflare/staging-schema.json").read_text(encoding="utf-8"))
MIGRATION = (ROOT / "cloudflare/migrations/20261210_paypal_native_billing_rebuild.sql").read_text(encoding="utf-8")
LEGACY_COLS = "catalog_key,item_type,display_name,billing_type,amount_cents,interval_unit,interval_count,minutes_granted,stripe_product_id,stripe_price_id,status,is_public,sort_order"


def fresh_db():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("PRAGMA foreign_keys = ON")
    for obj in SNAPSHOT["objects"]:
        db.execute(obj["sql"])
    # Production-shaped legacy rows: three Stripe-backed active plans, the custom Minute Vault item,
    # a retired plan, and a child row that references a membership catalog key.
    rows = [
        ("membership_starter", "membership", "Starter", "recurring", 9900, "month", 1, 400, "prod_s", "price_s", "active", 1, 10),
        ("membership_growth", "membership", "Growth", "recurring", 24900, "month", 1, 1000, "prod_g", "price_g", "active", 1, 20),
        ("membership_scale", "membership", "Scale", "recurring", 49900, "month", 1, 2000, "prod_x", "price_x", "active", 1, 30),
        ("membership_standard", "membership", "Standard", "recurring", 9900, "month", 1, 400, "prod_old", "price_old", "retired", 0, 90),
        ("custom_minutes", "minute_bundle", "Minute Vault", "one_time", 33, None, None, 1, "prod_m", "price_m", "active", 1, 50),
    ]
    db.executemany(f"INSERT INTO avr_billing_catalog({LEGACY_COLS}) VALUES({','.join('?' * 13)})", rows)
    cust_cols = {r[1]: r for r in db.execute("PRAGMA table_info(avr_customers)")}
    required = [c for c, r in cust_cols.items() if r[3] and r[4] is None and not r[5]]
    values = {c: ("cust-1" if c == "id" else "x@example.com" if "email" in c else "x") for c in required}
    values.setdefault("id", "cust-1")
    db.execute(f"INSERT INTO avr_customers({','.join(values)}) VALUES({','.join('?' * len(values))})", list(values.values()))
    intent_cols = {r[1]: r for r in db.execute("PRAGMA table_info(avr_billing_checkout_intents)")}
    iv = {"intent_id": "intent-1", "customer_id": "cust-1", "membership_key": "membership_starter"}
    for c, r in intent_cols.items():
        if r[3] and r[4] is None and not r[5] and c not in iv:
            iv[c] = "{}" if c.endswith("_json") else "initial_membership" if c == "intent_type" else "pending" if c == "status" else "x-" + c
    db.execute(f"INSERT INTO avr_billing_checkout_intents({','.join(iv)}) VALUES({','.join('?' * len(iv))})", list(iv.values()))
    return db


def apply(db):
    # D1 executes a migration file as one atomic batch; emulate that.
    db.executescript("BEGIN;\n" + MIGRATION + "\nCOMMIT;")


def expect_fail(db, sql, args=()):
    try:
        db.execute(sql, args)
    except sqlite3.IntegrityError:
        return
    raise AssertionError("expected constraint failure: " + sql)


# ---- 1. happy path on production-shaped data
db = fresh_db()
apply(db)
assert db.execute("PRAGMA foreign_key_check").fetchall() == [], "dangling foreign keys after rebuild"
assert db.execute("SELECT name FROM sqlite_master WHERE name LIKE '_s69_%'").fetchall() == [], "temporary tables left behind"

members = db.execute("SELECT catalog_key,display_name,amount_cents,minutes_granted,status,is_public,payment_provider,stripe_price_id,paypal_plan_id FROM avr_billing_catalog WHERE item_type='membership' AND catalog_key<>'membership_standard' ORDER BY sort_order").fetchall()
assert members == [
    ("membership_beginner", "Apollo · Launch", 4900, 200, "draft", 0, "paypal", None, None),
    ("membership_starter", "Solaris · Growth", 9900, 400, "draft", 0, "paypal", None, None),
    ("membership_growth", "Atlas · Scale", 24900, 1000, "draft", 0, "paypal", None, None),
    ("membership_scale", "Olympus · Enterprise", 49900, 2000, "draft", 0, "paypal", None, None),
], members
retired = db.execute("SELECT status,stripe_price_id,json_extract(metadata_json,'$.retired_stripe_price_id') FROM avr_billing_catalog WHERE catalog_key='membership_standard'").fetchone()
assert retired == ("retired", None, "price_old"), retired
assert db.execute("SELECT status,is_public,amount_cents FROM avr_billing_catalog WHERE catalog_key='custom_minutes'").fetchone() == ("active", 1, 33)
assert db.execute("SELECT membership_key FROM avr_billing_checkout_intents WHERE intent_id='intent-1'").fetchone() == ("membership_starter",)
assert db.execute("SELECT COUNT(*) FROM avr_billing_catalog WHERE item_type='membership' AND status='active'").fetchone() == (0,)

# ---- 2. catalog invariants
expect_fail(db, "UPDATE avr_billing_catalog SET status='active' WHERE catalog_key='membership_beginner'")  # no PayPal plan yet
expect_fail(db, "UPDATE avr_billing_catalog SET is_public=1 WHERE catalog_key='membership_beginner'")  # public needs active
db.execute("UPDATE avr_billing_catalog SET paypal_product_id='PROD-1',paypal_plan_id='P-APOLLO',status='active',is_public=1 WHERE catalog_key='membership_beginner'")
expect_fail(db, "UPDATE avr_billing_catalog SET paypal_plan_id='P-APOLLO' WHERE catalog_key='membership_starter'")  # plan IDs unique

# ---- 3. membership invariants
base = "INSERT INTO avr_customer_memberships(membership_id,customer_id,membership_key,status,amount_cents,paypal_subscription_id,paypal_plan_id) VALUES(?,?,?,?,?,?,?)"
expect_fail(db, base, ("m0", "cust-1", "membership_beginner", "active", 4900, None, "P-APOLLO"))  # active needs subscription ID
expect_fail(db, base, ("m0", "cust-1", "membership_beginner", "active", 4900, "I-SUB", None))  # and plan ID
db.execute(base, ("m1", "cust-1", "membership_beginner", "pending", 4900, None, None))  # pending before approval is fine
expect_fail(db, base, ("m2", "cust-1", "membership_starter", "pending", 9900, None, None))  # one current membership
db.execute("UPDATE avr_customer_memberships SET status='active',paypal_subscription_id='I-SUB',paypal_plan_id='P-APOLLO' WHERE membership_id='m1'")
db.execute("UPDATE avr_customer_memberships SET status='suspended' WHERE membership_id='m1'")
expect_fail(db, base, ("m3", "cust-1", "membership_starter", "pending", 9900, None, None))  # suspended still counts as current
db.execute("UPDATE avr_customer_memberships SET status='canceled' WHERE membership_id='m1'")
db.execute(base, ("m4", "cust-1", "membership_starter", "pending", 9900, None, None))  # reactivation after cancel

# ---- 4. billing-cycle ledger: one row per sale, one initial per membership
pay = "INSERT INTO avr_paypal_subscription_payments(payment_id,customer_id,membership_id,paypal_subscription_id,paypal_sale_id,purpose,amount_cents,setup_fee_cents,status,cycle_start,cycle_end) VALUES(?,?,?,?,?,?,?,?,?,?,?)"
db.execute(pay, ("p1", "cust-1", "m1", "I-SUB", "SALE-1", "initial", 11869, 6969, "completed", "2026-12-10", "2027-01-10"))
expect_fail(db, pay, ("p2", "cust-1", "m1", "I-SUB", "SALE-1", "renewal", 4900, 0, "completed", "2027-01-10", "2027-02-10"))  # replayed sale
expect_fail(db, pay, ("p3", "cust-1", "m1", "I-SUB", "SALE-3", "initial", 11869, 6969, "completed", "2027-01-10", "2027-02-10"))  # second initial
expect_fail(db, pay, ("p4", "cust-1", "m1", "I-SUB", "SALE-4", "renewal", 4900, 6969, "completed", "2027-01-10", "2027-02-10"))  # setup fee on renewal
expect_fail(db, pay, ("p5", "cust-1", "m1", "I-SUB", "SALE-5", "renewal", 4900, 0, "pending", "2027-01-10", "2027-02-10"))  # only final states
db.execute(pay, ("p6", "cust-1", "m1", "I-SUB", "SALE-6", "renewal", 4900, 0, "completed", "2027-01-10", "2027-02-10"))
assert db.execute("PRAGMA foreign_key_check").fetchall() == []

# ---- 5. guards: refuses a second run, and refuses when memberships exist; nothing changes on abort
for label, setup in (("second run", lambda d: apply(d)), ("non-empty memberships", None)):
    d = fresh_db()
    if setup:
        setup(d)
    else:
        legacy = "INSERT INTO avr_customer_memberships(membership_id,customer_id,membership_key,status,amount_cents) VALUES('legacy','cust-1','membership_starter','pending',9900)"
        d.execute(legacy)
    before = d.execute("SELECT sql FROM sqlite_master ORDER BY name").fetchall(), d.execute("SELECT * FROM avr_billing_catalog ORDER BY catalog_key").fetchall()
    try:
        apply(d)
    except sqlite3.IntegrityError:
        d.execute("ROLLBACK")
    else:
        raise AssertionError(f"migration should abort on {label}")
    after = d.execute("SELECT sql FROM sqlite_master ORDER BY name").fetchall(), d.execute("SELECT * FROM avr_billing_catalog ORDER BY catalog_key").fetchall()
    assert before == after, f"abort on {label} left partial changes"

print("PASS: PayPal-native rebuild keeps FK integrity, seeds four draft canonical plans, drops Stripe requirements, enforces PayPal plan/subscription IDs, one-sale-one-cycle ledger, and aborts atomically on non-empty memberships or re-run.")
print("LIMIT: in-memory SQLite against the staging snapshot; not executed on Cloudflare D1.")
