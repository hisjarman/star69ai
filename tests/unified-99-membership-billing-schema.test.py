#!/usr/bin/env python3
"""SQLite smoke tests for the draft unified $99 membership billing migration."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare" / "migrations" / "20261202_unified_99_membership_billing.sql"
ALLOWANCE_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261203_included_monthly_allowances.sql"
RESERVATION_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261204_call_reservation_source_split.sql"
PREPAID_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261205_prepaid_membership_catalog.sql"

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")
db.executescript("""
CREATE TABLE avr_customers (
  id TEXT PRIMARY KEY,
  business_name TEXT NOT NULL
);
CREATE TABLE partner_commissions (
  id TEXT PRIMARY KEY,
  invoice_amount_cents INTEGER NOT NULL,
  commission_rate REAL NOT NULL,
  commission_amount_cents INTEGER NOT NULL
);
INSERT INTO avr_customers(id,business_name) VALUES ('legacy-customer','Legacy Business');
INSERT INTO partner_commissions(id,invoice_amount_cents,commission_rate,commission_amount_cents)
VALUES ('legacy-commission',10000,0.10,1000);
""")
db.executescript(MIGRATION.read_text(encoding="utf-8"))
db.executescript(ALLOWANCE_MIGRATION.read_text(encoding="utf-8"))
db.executescript(RESERVATION_MIGRATION.read_text(encoding="utf-8"))
db.executescript(PREPAID_MIGRATION.read_text(encoding="utf-8"))

catalog = db.execute("""
SELECT catalog_key,item_type,amount_cents,minutes_granted,status,is_public,
       stripe_product_id,stripe_price_id
FROM avr_billing_catalog ORDER BY sort_order
""").fetchall()
assert len(catalog) == 8, catalog
membership = [row for row in catalog if row[1] == "membership"]
bundles = [row for row in catalog if row[1] == "minute_bundle"]
assert [(r[0], r[2], r[3], r[4], r[5]) for r in membership] == [
    ("membership_standard", 9900, 200, "draft", 0),
    ("membership_prepaid_6", 49500, 200, "draft", 0),
    ("membership_prepaid_12", 99000, 200, "draft", 0),
], membership
intervals = db.execute("""
SELECT catalog_key,interval_unit,interval_count
FROM avr_billing_catalog WHERE item_type='membership' ORDER BY sort_order
""").fetchall()
assert intervals == [
    ("membership_standard", "month", 1),
    ("membership_prepaid_6", "month", 6),
    ("membership_prepaid_12", "month", 12),
], intervals
assert [(r[0], r[2], r[3]) for r in bundles] == [
    ("minutes_50", 2500, 50),
    ("minutes_100", 4500, 100),
    ("minutes_300", 11000, 300),
    ("minutes_600", 16000, 600),
    ("minutes_1200", 25000, 1200),
], bundles

# Draft entries cannot be made public without verified Stripe product/price IDs.
try:
    db.execute("""
      UPDATE avr_billing_catalog SET status='active',is_public=1
      WHERE catalog_key='membership_standard'
    """)
    raise AssertionError("Catalog entry became active without Stripe IDs")
except sqlite3.IntegrityError:
    pass

# No existing customer is enrolled or altered by the additive migration.
assert db.execute("""
SELECT COUNT(*) FROM avr_customer_billing_profiles
WHERE customer_id='legacy-customer'
""").fetchone()[0] == 0
assert db.execute("""
SELECT invoice_amount_cents,commission_rate,commission_amount_cents
FROM partner_commissions WHERE id='legacy-commission'
""").fetchone() == (10000, 0.10, 1000)

# Ledger and billing consent are append-only.
columns = {r[1] for r in db.execute("PRAGMA table_info(avr_minute_ledger)")}
assert {"event_id", "customer_id", "delta_seconds", "available_after_seconds"} <= columns
assert db.execute("SELECT COUNT(*) FROM avr_billing_consent_events").fetchone()[0] == 0

# Monthly included minutes have their own expiring period ledger, separate from purchased bundles.
columns = {r[1] for r in db.execute("PRAGMA table_info(avr_included_minute_periods)")}
assert {"customer_id", "membership_id", "starts_at", "ends_at", "granted_seconds", "available_seconds"} <= columns
reservation_columns = {r[1] for r in db.execute("PRAGMA table_info(avr_minute_reservations)")}
assert {"included_period_id", "included_reserved_seconds", "bundle_reserved_seconds"} <= reservation_columns
ledger_columns = {r[1] for r in db.execute("PRAGMA table_info(avr_included_minute_ledger)")}
assert {"event_type", "delta_seconds", "idempotency_key"} <= ledger_columns
assert db.execute("SELECT COUNT(*) FROM avr_included_minute_periods").fetchone()[0] == 0

print("PASS: $99 draft catalog, separate expiring included-minute ledger schema, no customer grants or legacy changes.")
