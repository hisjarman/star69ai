#!/usr/bin/env python3
"""Regression contract for the founder-approved four-plan membership catalog."""
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
migration = (ROOT / "cloudflare/migrations/20261211_four_membership_catalog_alignment.sql").read_text(encoding="utf-8")
apollo_price_migration = (ROOT / "cloudflare/migrations/20261211_apollo_price_correction.sql").read_text(encoding="utf-8")
upper_tier_price_migration = (ROOT / "cloudflare/migrations/20261211_upper_tier_price_correction.sql").read_text(encoding="utf-8")
topup_migration = (ROOT / "cloudflare/migrations/20261212_atlas_minutes_and_membership_rate_topups.sql").read_text(encoding="utf-8")
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
admin = (ROOT / "admin/index.html").read_text(encoding="utf-8")
admin_js = (ROOT / "admin/admin.js").read_text(encoding="utf-8")
client_js = (ROOT / "client/client.js").read_text(encoding="utf-8")

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE avr_billing_catalog (
 catalog_key TEXT PRIMARY KEY,
 item_type TEXT NOT NULL,
 display_name TEXT NOT NULL,
 description TEXT NOT NULL DEFAULT '',
 billing_type TEXT NOT NULL,
 amount_cents INTEGER,
 currency TEXT NOT NULL DEFAULT 'usd',
 interval_unit TEXT,
 interval_count INTEGER,
 minutes_granted INTEGER NOT NULL DEFAULT 0,
 entitlement_key TEXT,
 stripe_product_id TEXT,
 stripe_price_id TEXT,
 status TEXT NOT NULL DEFAULT 'draft',
 is_public INTEGER NOT NULL DEFAULT 0,
 commissionable INTEGER NOT NULL DEFAULT 0,
 sort_order INTEGER NOT NULL DEFAULT 0,
 version INTEGER NOT NULL DEFAULT 1,
 metadata_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT,
 updated_at TEXT
);
INSERT INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,stripe_product_id,stripe_price_id,status,is_public)
VALUES
('membership_starter','membership','Starter','', 'recurring',9900,'usd','month',1,400,'prod_solaris','price_solaris','active',1),
('membership_growth','membership','Growth','', 'recurring',24900,'usd','month',1,1000,'prod_atlas','price_atlas','active',1),
('membership_scale','membership','Scale','', 'recurring',49900,'usd','month',1,2000,'prod_olympus','price_olympus','active',1);
""")
db.executescript(migration)
db.executescript(apollo_price_migration)
db.executescript(upper_tier_price_migration)
db.executescript(topup_migration)

rows = db.execute(
    "SELECT catalog_key,display_name,amount_cents,minutes_granted,status,is_public,stripe_product_id,stripe_price_id "
    "FROM avr_billing_catalog WHERE item_type='membership' ORDER BY sort_order"
).fetchall()
assert len(rows) == 4, rows
by_key = {row[0]: row for row in rows}
expected = {
    "membership_apollo": ("Apollo · Launch", 6900, 200, "draft", 0),
    "membership_starter": ("Solaris · Growth", 9900, 400, "draft", 0),
    "membership_growth": ("Atlas · Scale", 26900, 1200, "draft", 0),
    "membership_scale": ("Olympus · Enterprise", 36900, 2000, "draft", 0),
}
for key, values in expected.items():
    row = by_key[key]
    assert row[1:6] == values, (key, row)
# Existing three Stripe product/price IDs must be preserved, not guessed or replaced.
assert by_key["membership_starter"][6:] == ("prod_solaris", "price_solaris")
assert by_key["membership_growth"][6:] == ("prod_atlas", "price_atlas")
assert by_key["membership_scale"][6:] == ("prod_olympus", "price_olympus")
assert by_key["membership_apollo"][6:] == (None, None)

# A fresh isolated staging catalog receives all four plans as draft rows with no
# Stripe IDs. This prevents staging from importing historical/live Stripe identifiers.
fresh = sqlite3.connect(":memory:")
fresh.executescript("""
CREATE TABLE avr_billing_catalog (
 catalog_key TEXT PRIMARY KEY, item_type TEXT NOT NULL, display_name TEXT NOT NULL,
 description TEXT NOT NULL DEFAULT '', billing_type TEXT NOT NULL, amount_cents INTEGER,
 currency TEXT NOT NULL DEFAULT 'usd', interval_unit TEXT, interval_count INTEGER,
 minutes_granted INTEGER NOT NULL DEFAULT 0, entitlement_key TEXT, stripe_product_id TEXT,
 stripe_price_id TEXT, status TEXT NOT NULL DEFAULT 'draft', is_public INTEGER NOT NULL DEFAULT 0,
 commissionable INTEGER NOT NULL DEFAULT 0, sort_order INTEGER NOT NULL DEFAULT 0,
 version INTEGER NOT NULL DEFAULT 1, metadata_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT, updated_at TEXT
);
""")
fresh.executescript(migration)
fresh.executescript(apollo_price_migration)
fresh.executescript(upper_tier_price_migration)
fresh.executescript(topup_migration)
fresh_rows = fresh.execute(
    "SELECT catalog_key,amount_cents,minutes_granted,status,is_public,stripe_product_id,stripe_price_id "
    "FROM avr_billing_catalog WHERE item_type='membership'"
).fetchall()
assert len(fresh_rows) == 4, fresh_rows
assert {row[0] for row in fresh_rows} == set(expected)
assert all(row[3:7] == ("draft", 0, None, None) for row in fresh_rows)

# Existing draft rows without Stripe IDs must remain hidden after the migration.
draft_existing = sqlite3.connect(":memory:")
draft_existing.executescript("""
CREATE TABLE avr_billing_catalog (
 catalog_key TEXT PRIMARY KEY, item_type TEXT NOT NULL, display_name TEXT NOT NULL,
 description TEXT NOT NULL DEFAULT '', billing_type TEXT NOT NULL, amount_cents INTEGER,
 currency TEXT NOT NULL DEFAULT 'usd', interval_unit TEXT, interval_count INTEGER,
 minutes_granted INTEGER NOT NULL DEFAULT 0, entitlement_key TEXT, stripe_product_id TEXT,
 stripe_price_id TEXT, status TEXT NOT NULL DEFAULT 'draft', is_public INTEGER NOT NULL DEFAULT 0,
 commissionable INTEGER NOT NULL DEFAULT 0, sort_order INTEGER NOT NULL DEFAULT 0,
 version INTEGER NOT NULL DEFAULT 1, metadata_json TEXT NOT NULL DEFAULT '{}',
 created_at TEXT, updated_at TEXT
);
INSERT INTO avr_billing_catalog
(catalog_key,item_type,display_name,description,billing_type,amount_cents,currency,
 interval_unit,interval_count,minutes_granted,status,is_public)
VALUES
('membership_starter','membership','Legacy Solaris','', 'recurring',9900,'usd','month',1,400,'draft',0),
('membership_growth','membership','Legacy Atlas','', 'recurring',24900,'usd','month',1,1000,'draft',0),
('membership_scale','membership','Legacy Olympus','', 'recurring',49900,'usd','month',1,2000,'draft',0);
""")
draft_existing.executescript(migration)
draft_existing.executescript(apollo_price_migration)
draft_existing.executescript(upper_tier_price_migration)
draft_existing.executescript(topup_migration)
draft_rows = draft_existing.execute(
    "SELECT status,is_public,stripe_product_id,stripe_price_id FROM avr_billing_catalog WHERE item_type='membership'"
).fetchall()
assert len(draft_rows) == 4, draft_rows
assert all(row == ("draft", 0, None, None) for row in draft_rows)

# Worker recognizes the Apollo entitlement while the database keeps it draft-only.
assert 'apollo:{name:"Apollo · Launch",price:69,minutes:200' in worker
assert 'growth:{name:"Atlas · Scale",price:269,minutes:1200' in worker
assert 'pro:{name:"Olympus · Enterprise",price:369,minutes:2000' in worker
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
assert '<div class="price">$269<span>/month</span></div>' in pricing
assert '<div class="price">$369<span>/month</span></div>' in pricing
assert "$69" in (ROOT / "pricing.html").read_text(encoding="utf-8")
assert "Apollo · Launch · $69/mo · 200 min" in admin_js
assert "Optional premium features and bespoke work are separately scoped and quoted" in (ROOT / "pricing.html").read_text(encoding="utf-8")
assert "Advanced features, extra integrations and custom workflows beyond the included allowance are separately quoted" in (ROOT / "pricing.html").read_text(encoding="utf-8")
assert '"membership_apollo","membership_starter","membership_growth","membership_scale"' in worker
assert 'customer.plan_key==="apollo"?"membership_apollo"' in worker
assert 'WHEN ?=\'apollo\' THEN 200' in worker
assert "NULL,NULL,'draft',0,0,5,1" in migration
for label in ["Apollo · Launch", "Solaris · Growth", "Atlas · Scale", "Olympus · Enterprise"]:
    assert label in admin
    assert label in admin_js
    assert label in client_js
assert 'membership_apollo:"Apollo · Launch"' in client_js

print("PASS: four membership catalog values, legacy Stripe ID preservation, Apollo draft gate, and Worker entitlement mapping.")
print("LIMIT: Apollo remains unavailable for checkout until its Stripe test product/price is created; this does not enable production billing.")
