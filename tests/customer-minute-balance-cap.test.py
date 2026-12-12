#!/usr/bin/env python3
"""Regression tests for Star69AI's hard 5,000-minute customer balance ceiling."""
from pathlib import Path
import json
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
migration = (ROOT / "cloudflare/migrations/20261208_customer_minute_balance_cap_5000.sql").read_text(encoding="utf-8")

assert "const MAX_CUSTOMER_MINUTES=5000;" in worker
assert "const MAX_CUSTOMER_SECONDS=MAX_CUSTOMER_MINUTES*60;" in worker
assert "customerMinuteCapacity(env,customer.id,totalBundleMinutes+(membership?Number(membership.minutes_granted||0):0))" in worker
assert 'return {attempted:false,reason:"automatic_topups_not_offered"};' in worker
assert "minuteBalanceLimit:MAX_CUSTOMER_MINUTES" in worker
assert "requestedBundleMinutes>10000" not in worker
assert "customer_minute_balance_limit_exceeded" in migration
assert "avr_minute_checkout_cap_insert" in migration
assert "avr_minute_auto_topup_cap_insert" in migration

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE avr_customers(id TEXT PRIMARY KEY);
CREATE TABLE avr_minute_balances(customer_id TEXT PRIMARY KEY,available_seconds INTEGER NOT NULL DEFAULT 0,reserved_seconds INTEGER NOT NULL DEFAULT 0,disputed_seconds INTEGER NOT NULL DEFAULT 0);
CREATE TABLE avr_included_minute_periods(period_id TEXT PRIMARY KEY,customer_id TEXT,status TEXT,ends_at TEXT,available_seconds INTEGER,reserved_seconds INTEGER);
CREATE TABLE avr_billing_catalog(catalog_key TEXT PRIMARY KEY,minutes_granted INTEGER);
CREATE TABLE avr_customer_memberships(membership_id TEXT PRIMARY KEY,customer_id TEXT,membership_key TEXT,status TEXT,current_period_end TEXT,updated_at TEXT);
CREATE TABLE avr_billing_checkout_intents(intent_id TEXT PRIMARY KEY,customer_id TEXT,status TEXT,expires_at TEXT,price_snapshot_json TEXT);
CREATE TABLE avr_customer_auto_topup_attempts(attempt_id TEXT PRIMARY KEY,customer_id TEXT,status TEXT,total_minutes INTEGER);
""")
db.executescript(migration)

def blocked(statement, values=()):
    try:
        db.execute(statement, values)
        return False
    except sqlite3.IntegrityError as exc:
        assert "customer_minute_balance_limit_exceeded" in str(exc)
        return True

# Exactly 5,000 committed minutes is allowed; any additional second is denied.
db.execute("INSERT INTO avr_customers(id) VALUES('exact')")
db.execute("INSERT INTO avr_billing_catalog(catalog_key,minutes_granted) VALUES('starter',1000)")
db.execute("INSERT INTO avr_customer_memberships VALUES('m-exact','exact','starter','active','2099-01-01T00:00:00Z','2026-12-08')")
db.execute("INSERT INTO avr_minute_balances(customer_id,available_seconds) VALUES('exact',240000)")
assert blocked("UPDATE avr_minute_balances SET available_seconds=available_seconds+60 WHERE customer_id='exact'")
assert blocked("UPDATE avr_minute_balances SET disputed_seconds=60 WHERE customer_id='exact'")

# No bonus minutes are issued: 600 purchased minutes means exactly 600 credited.
assert blocked(
    "INSERT INTO avr_billing_checkout_intents(intent_id,customer_id,status,price_snapshot_json) VALUES('i-exact','exact','pending',?)",
    (json.dumps({"bundle":{"totalMinutes":600}}),)
)
assert blocked(
    "INSERT INTO avr_customer_auto_topup_attempts(attempt_id,customer_id,status,total_minutes) VALUES('a-exact','exact','pending',660)"
)

# Membership allowances are included even before the first included-period row exists.
db.execute("INSERT INTO avr_customers(id) VALUES('allowance')")
db.execute("INSERT INTO avr_minute_balances(customer_id,available_seconds) VALUES('allowance',240060)")
assert blocked(
    "INSERT INTO avr_included_minute_periods VALUES('p-allowance','allowance','active','2099-01-01T00:00:00Z',60000,60000)"
)

# A balance of 4,999 minutes can accept a one-minute pending purchase, but not two.
db.execute("INSERT INTO avr_customers(id) VALUES('near')")
db.execute("INSERT INTO avr_minute_balances(customer_id,available_seconds) VALUES('near',299940)")
assert not blocked(
    "INSERT INTO avr_billing_checkout_intents(intent_id,customer_id,status,price_snapshot_json) VALUES('i-near','near','pending',?)",
    (json.dumps({"bundle":{"totalMinutes":1}}),)
)
assert blocked(
    "INSERT INTO avr_billing_checkout_intents(intent_id,customer_id,status,price_snapshot_json) VALUES('i-over','near','pending',?)",
    (json.dumps({"bundle":{"totalMinutes":2}}),)
)

print("PASS: 5,000-minute cap, included allowances, pending manual purchases, no bonuses and disabled auto-top-ups.")
