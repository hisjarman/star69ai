#!/usr/bin/env python3
"""Regression contract for the 2026-12-08 authoritative Star69AI pricing model."""
from pathlib import Path
import sqlite3

ROOT=Path(__file__).resolve().parents[1]
sql=(ROOT/"cloudflare/migrations/20261208_authoritative_custom_minute_pricing.sql").read_text(encoding="utf-8")
worker=(ROOT/"cloudflare/platform-worker.js").read_text(encoding="utf-8")
pricing=(ROOT/"pricing.html").read_text(encoding="utf-8")
assert '"price_per_minute_cents":33' in sql
assert '"bonus_threshold_minutes":600' in sql
assert '"expiry":"never"' in sql
assert "MAX_CUSTOMER_MINUTES=5000" in worker
assert "amountCents=baseMinutes*33" in worker
assert "baseMinutes>=600?Math.floor(baseMinutes*0.10):0" in worker
assert "expiresAt=null" in worker
assert "purchased and bonus Minute Vault credits never expire" in worker
assert "addTwelveMonthsIso" not in worker
assert "any whole-minute quantity at $0.33 per minute" in pricing
assert "Purchased and bonus minutes never expire" in pricing
assert "600 + 60 bonus" not in pricing
assert "100 minutes</h3>" not in pricing and "300 minutes</h3>" not in pricing
assert "$198" not in pricing and "$99</div>" not in pricing
assert "expire 12 months" not in pricing.lower()

db=sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE avr_billing_catalog(
 catalog_key TEXT PRIMARY KEY,item_type TEXT NOT NULL,display_name TEXT NOT NULL,
 description TEXT NOT NULL DEFAULT '',billing_type TEXT NOT NULL,amount_cents INTEGER,
 currency TEXT NOT NULL DEFAULT 'usd',interval_unit TEXT,interval_count INTEGER,
 minutes_granted INTEGER NOT NULL CHECK(item_type<>'minute_bundle' OR minutes_granted>0),
 stripe_product_id TEXT,stripe_price_id TEXT,status TEXT NOT NULL DEFAULT 'draft',
 is_public INTEGER NOT NULL DEFAULT 0,metadata_json TEXT NOT NULL DEFAULT '{}',
 updated_at TEXT NOT NULL DEFAULT '2026-12-08'
);
CREATE TABLE avr_minute_bundle_purchases(purchase_id TEXT PRIMARY KEY,status TEXT,expires_at TEXT,updated_at TEXT);
INSERT INTO avr_billing_catalog(catalog_key,item_type,display_name,billing_type,amount_cents,minutes_granted,stripe_product_id,stripe_price_id,status,is_public)
VALUES
 ('custom_minutes','minute_bundle','Old custom top-up','one_time',33,1,'prod_old','price_old','active',1),
 ('minutes_100','minute_bundle','100-minute top-up','one_time',3300,100,'prod_old','price_old','active',1),
 ('membership_starter','membership','Starter','recurring',9900,400,NULL,NULL,'active',1),
 ('membership_growth','membership','Growth','recurring',24900,1000,NULL,NULL,'active',1),
 ('membership_scale','membership','Scale','recurring',49900,2000,NULL,NULL,'active',1);
""")
db.executescript(sql)
rows=db.execute("SELECT catalog_key,display_name,amount_cents,status,is_public,stripe_price_id,metadata_json FROM avr_billing_catalog WHERE item_type='minute_bundle'").fetchall()
assert rows[0][2:5]==(33,"active",1)
assert all(r[1]=="Retired legacy minute bundle" and r[2:5]==(0,"retired",0) and r[5] is None for r in rows if r[0]!="custom_minutes")
assert '"expiry":"never"' in rows[0][6]
try:
 db.execute("UPDATE avr_billing_catalog SET status='active',is_public=1,amount_cents=3300 WHERE catalog_key='minutes_100'")
 raise AssertionError("retired fixed bundle was reactivated")
except sqlite3.IntegrityError as exc:
 assert "retired_minute_bundle_do_not_reactivate" in str(exc)
try:
 db.execute("INSERT INTO avr_billing_catalog(catalog_key,item_type,display_name,billing_type,amount_cents,minutes_granted,status,is_public) VALUES('minutes_500','minute_bundle','500-minute top-up','one_time',16500,500,'active',1)")
 raise AssertionError("new fixed minute bundle was inserted")
except sqlite3.IntegrityError as exc:
 assert "fixed_minute_bundles_not_supported" in str(exc)
print("PASS: one active custom-quantity top-up, $0.33/minute, 600+ bonus, non-expiring purchased credits, and retired fixed bundles.")
