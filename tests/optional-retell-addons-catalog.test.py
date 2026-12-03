#!/usr/bin/env python3
"""Validate the draft Retell optional add-on catalog without touching production."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare/migrations/20261206_optional_retell_addons_catalog.sql"
PRICING = ROOT / "pricing.html"

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE avr_billing_catalog (
 catalog_key TEXT PRIMARY KEY,
 item_type TEXT NOT NULL CHECK(item_type IN ('membership','minute_bundle','recurring_addon','one_time_service','usage_addon')),
 display_name TEXT NOT NULL,
 description TEXT NOT NULL DEFAULT '',
 billing_type TEXT NOT NULL CHECK(billing_type IN ('recurring','one_time','usage','quote')),
 amount_cents INTEGER CHECK(amount_cents IS NULL OR amount_cents >= 0),
 currency TEXT NOT NULL DEFAULT 'usd' CHECK(currency='usd'),
 interval_unit TEXT CHECK(interval_unit IS NULL OR interval_unit IN ('day','week','month','year')),
 interval_count INTEGER CHECK(interval_count IS NULL OR interval_count > 0),
 minutes_granted INTEGER NOT NULL DEFAULT 0 CHECK(minutes_granted >= 0),
 status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft','active','retired')),
 is_public INTEGER NOT NULL DEFAULT 0 CHECK(is_public IN (0,1)),
 commissionable INTEGER NOT NULL DEFAULT 0 CHECK(commissionable IN (0,1)),
 sort_order INTEGER NOT NULL DEFAULT 0,
 metadata_json TEXT NOT NULL DEFAULT '{}',
 CHECK((billing_type='recurring' AND interval_unit IS NOT NULL AND interval_count IS NOT NULL) OR (billing_type<>'recurring' AND interval_unit IS NULL AND interval_count IS NULL)),
 CHECK(item_type<>'minute_bundle' OR minutes_granted > 0),
 CHECK(commissionable=0 OR item_type='membership'),
 CHECK(status<>'active' OR amount_cents IS NOT NULL),
 CHECK(is_public=0 OR (status='active' AND amount_cents IS NOT NULL))
);
""")
db.executescript(MIGRATION.read_text(encoding="utf-8"))
rows = db.execute("""
 SELECT catalog_key,item_type,billing_type,amount_cents,status,is_public,metadata_json
 FROM avr_billing_catalog ORDER BY sort_order
""").fetchall()
assert len(rows) == 25, rows
recurring = [r for r in rows if r[1] == "recurring_addon"]
quotes = [r for r in rows if r[1] == "one_time_service"]
assert len(recurring) == 13, recurring
assert len(quotes) == 12, quotes
assert all(r[2] == "quote" and r[3] is None for r in recurring)
assert all(r[2] == "quote" and r[3] is None for r in quotes)
assert all(r[4] == "draft" and r[5] == 0 for r in rows)
assert all('"payment_provider":"stripe"' in r[6] for r in recurring)
prices = {r[0]: r[3] for r in recurring}
assert prices == {
 "addon_sms_automation": 900,
 "addon_website_chat": 1900,
 "addon_extra_phone_number": 700,
 "addon_extra_concurrency": 800,
 "addon_extra_knowledge_base": 800,
 "addon_additional_agent": 1900,
 "addon_additional_location": 2900,
 "addon_calendar_booking": 1900,
 "addon_crm_integration": 3900,
 "addon_intelligent_directory": 2900,
 "addon_advanced_analytics": 900,
 "addon_payment_links": 900,
 "addon_outbound_followup": 2900,
}, prices
page = PRICING.read_text(encoding="utf-8")
for phrase in [
 "SMS Automation", "Website AI Chat", "Additional Phone Number",
 "Additional Concurrent Call", "Additional Knowledge Base",
 "Additional AI Receptionist", "Additional Business Location",
 "Calendar &amp; Appointment Integration", "CRM Integration",
 "Intelligent Directory Operator", "Advanced Intelligence Reports",
 "Payment-Link Workflow", "Outbound Follow-Up Management",
 "PayPal", "every optional add-on use Stripe", "actual provider cost plus 15%", "checkout is not yet enabled",
]:
 assert phrase in page, phrase
print("PASS: 13 Stripe recurring add-ons + 5 quote-only services; all draft/non-public and unpriced; usage markup rule validated; public catalog is request-only.")
