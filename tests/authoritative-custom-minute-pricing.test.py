#!/usr/bin/env python3
"""Regression contract for membership-rate extra minutes and non-expiring purchased credits."""
from pathlib import Path
import sqlite3

ROOT=Path(__file__).resolve().parents[1]
legacy_sql=(ROOT/"cloudflare/migrations/20261208_authoritative_custom_minute_pricing.sql").read_text(encoding="utf-8")
policy_sql=(ROOT/"cloudflare/migrations/20261212_atlas_minutes_and_membership_rate_topups.sql").read_text(encoding="utf-8")
worker=(ROOT/"cloudflare/platform-worker.js").read_text(encoding="utf-8")
pricing=(ROOT/"pricing.html").read_text(encoding="utf-8")

# Historical migration is retained for reproducibility; the new additive migration
# supersedes its fixed $0.33 rate and bonus rule.
assert '"price_per_minute_cents":33' in legacy_sql
assert '"bonus_threshold_minutes":600' in legacy_sql
assert "membership_effective_rate" in policy_sql
assert "minutes_granted=1200" in policy_sql
assert "'$.bonus_minutes',0" in policy_sql
assert "MAX_CUSTOMER_MINUTES=5000" in worker
assert "Math.round(baseBundleMinutes*Number(topupMembership.amount_cents)/Number(topupMembership.minutes_granted))" in worker
assert "bonusBundleMinutes=0" in worker
assert "unitRateNumeratorCents" in worker
assert "unitRateDenominatorMinutes" in worker
assert "price_data][unit_amount]" in worker
assert "customerRateTopup=bundleKey===\"custom_minutes\"" in worker
assert "bundleMetadata.pricing_model!==\"membership_effective_rate\"" in worker
assert "customRateTopup?catalogMetadata.pricing_model!==\"membership_effective_rate\"" in worker
assert "bonusMinutes=0" in worker
assert "purchased extra-minute credits never expire" in worker
assert "addTwelveMonthsIso" not in worker
assert "membership's effective per-minute rate" in pricing
assert "purchased extra minutes never expire" in pricing.lower()
assert "600 + 60 bonus" not in pricing and "$198" not in pricing
assert "expire 12 months" not in pricing.lower()
assert "12-month expiry" not in worker.lower()
assert "purchased credits do not expire" in worker
assert "automatic minute top-ups and post-allowance overage billing are not available" in pricing.lower()
assert "if both balances are exhausted, calls stop or follow your configured fallback" in pricing.lower()
assert "automatic overage is off by default" not in pricing.lower()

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
 ('membership_growth','membership','Atlas','recurring',26900,1000,NULL,NULL,'draft',0);
""")
db.executescript(legacy_sql)
db.executescript(policy_sql)
custom=db.execute("SELECT amount_cents,minutes_granted,status,is_public,stripe_price_id,metadata_json FROM avr_billing_catalog WHERE catalog_key='custom_minutes'").fetchone()
assert custom[:5]==(0,1,"draft",0,None),custom
assert '"pricing_model":"membership_effective_rate"' in custom[5]
assert '"never_expires":true' in custom[5]
atlas=db.execute("SELECT minutes_granted,status,is_public FROM avr_billing_catalog WHERE catalog_key='membership_growth'").fetchone()
assert atlas==(1200,"draft",0),atlas
fixed=db.execute("SELECT display_name,amount_cents,status,is_public,stripe_price_id FROM avr_billing_catalog WHERE catalog_key='minutes_100'").fetchone()
assert fixed==("Retired legacy minute bundle",0,"retired",0,None),fixed
print("PASS: membership-rate top-ups, no bonus minutes, non-expiring paid credits, Atlas 1,200-minute allowance, and retired fixed bundles.")
