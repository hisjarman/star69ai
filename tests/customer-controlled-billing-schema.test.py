#!/usr/bin/env python3
"""SQLite smoke tests for the additive customer-controlled billing migration."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare" / "migrations" / "20261201_customer_controlled_billing_foundation.sql"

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
INSERT INTO avr_customers(id,business_name) VALUES ('customer-a','Test Business');
INSERT INTO partner_commissions(id,invoice_amount_cents,commission_rate,commission_amount_cents)
VALUES ('legacy-commission',10000,0.10,1000);
""")
db.executescript(MIGRATION.read_text(encoding="utf-8"))

# Catalog is deliberately not chargeable or publicly visible.
catalog = db.execute("""
SELECT catalog_key,item_type,billing_type,amount_cents,stripe_product_id,stripe_price_id,status,is_public,commissionable
FROM avr_billing_catalog
ORDER BY sort_order
""").fetchall()
assert len(catalog) >= 20, len(catalog)
assert all(row[3] is None and row[4] is None and row[5] is None for row in catalog)
assert all(row[6] == "draft" and row[7] == 0 for row in catalog)
assert all(row[8] == 0 for row in catalog if row[1] != "membership")
assert sum(1 for row in catalog if row[1] == "membership" and row[8] == 1) == 3

# A draft catalog item cannot be made public or active without an approved Stripe price.
try:
    db.execute("UPDATE avr_billing_catalog SET is_public=1 WHERE catalog_key='membership_essential'")
    raise AssertionError("Draft item was made public")
except sqlite3.IntegrityError:
    pass
try:
    db.execute("UPDATE avr_billing_catalog SET status='active' WHERE catalog_key='membership_essential'")
    raise AssertionError("Item without amount/Stripe IDs was activated")
except sqlite3.IntegrityError:
    pass

# Existing customers are not silently enrolled; the legacy commission row is preserved.
assert db.execute("SELECT COUNT(*) FROM avr_customer_billing_profiles").fetchone()[0] == 0
assert db.execute("SELECT commission_basis,eligible_revenue_cents,pricing_model_version FROM partner_commissions WHERE id='legacy-commission'").fetchone() == ("legacy_subscription", 0, "legacy_v1")

# Explicit new-model profile and membership can be recorded.
db.execute("""
INSERT INTO avr_customer_billing_profiles(customer_id,billing_model,service_status,calls_enabled)
VALUES ('customer-a','customer_controlled_v1','active',1)
""")
db.execute("""
INSERT INTO avr_customer_memberships(
 membership_id,customer_id,membership_key,status,stripe_customer_id,stripe_subscription_id,amount_cents,stripe_price_id
) VALUES ('membership-a','customer-a','membership_essential','active','cus_test_a','sub_test_a',3900,'price_test_essential')
""")
try:
    db.execute("""
    INSERT INTO avr_customer_memberships(
     membership_id,customer_id,membership_key,status,stripe_customer_id,stripe_subscription_id,amount_cents,stripe_price_id
    ) VALUES ('membership-b','customer-a','membership_growth','active','cus_test_a','sub_test_b',8900,'price_test_growth')
    """)
    raise AssertionError("Second current membership unexpectedly allowed")
except sqlite3.IntegrityError:
    pass

# Second-based balance and immutable ledger primitives.
db.execute("INSERT INTO avr_minute_balances(customer_id,available_seconds) VALUES ('customer-a',18000)")
db.execute("""
INSERT INTO avr_minute_ledger(
 event_id,customer_id,event_type,delta_seconds,source_type,source_reference,idempotency_key,
 available_after_seconds,reserved_after_seconds,disputed_after_seconds
) VALUES ('grant-1','customer-a','bundle_credit',18000,'stripe_invoice_line','il_1','grant:il_1',18000,0,0)
""")
db.execute("""
INSERT INTO avr_minute_reservations(call_id,customer_id,reserved_seconds,expires_at)
VALUES ('call-1','customer-a',3600,9999999999)
""")
db.execute("UPDATE avr_minute_balances SET available_seconds=available_seconds-3600,reserved_seconds=reserved_seconds+3600 WHERE customer_id='customer-a'")
assert db.execute("SELECT available_seconds,reserved_seconds FROM avr_minute_balances WHERE customer_id='customer-a'").fetchone() == (14400,3600)
try:
    db.execute("UPDATE avr_minute_ledger SET delta_seconds=1 WHERE event_id='grant-1'")
    raise AssertionError("Ledger update unexpectedly allowed")
except sqlite3.IntegrityError:
    pass
try:
    db.execute("DELETE FROM avr_minute_ledger WHERE event_id='grant-1'")
    raise AssertionError("Ledger delete unexpectedly allowed")
except sqlite3.IntegrityError:
    pass
try:
    db.execute("""
    INSERT INTO avr_minute_ledger(
     event_id,customer_id,event_type,delta_seconds,source_type,source_reference,idempotency_key,
     available_after_seconds,reserved_after_seconds,disputed_after_seconds
    ) VALUES ('grant-duplicate','customer-a','bundle_credit',18000,'stripe_invoice_line','il_1','grant:il_1',32400,3600,0)
    """)
    raise AssertionError("Duplicate idempotency key unexpectedly allowed")
except sqlite3.IntegrityError:
    pass

# Out-of-order Checkout completion must never downgrade an already-active subscription.
db.execute("UPDATE avr_customer_memberships SET stripe_subscription_id='sub_race',status='active' WHERE membership_id='membership-a'")
db.execute("""
INSERT OR IGNORE INTO avr_customer_memberships(
 membership_id,customer_id,membership_key,status,stripe_customer_id,stripe_subscription_id,stripe_price_id,amount_cents
) VALUES ('membership-race-duplicate','customer-a','membership_essential','incomplete','cus_test_a','sub_race','price_essential',3900)
""")
db.execute("""
UPDATE avr_customer_memberships
SET status=CASE WHEN status IN ('active','trialing') THEN status ELSE 'incomplete' END
WHERE stripe_subscription_id='sub_race'
""")
assert db.execute("SELECT status FROM avr_customer_memberships WHERE stripe_subscription_id='sub_race'").fetchone()[0] == "active"
assert db.execute("SELECT COUNT(*) FROM avr_customer_memberships WHERE customer_id='customer-a'").fetchone()[0] == 1

# A second, different current subscription is not inserted; it is recorded as a conflict and suspends service.
db.execute("INSERT INTO avr_customers(id,business_name,stripe_customer_id) VALUES('customer-b','Conflict Test','cus_test_b')")
db.execute("INSERT INTO avr_customer_billing_profiles(customer_id,billing_model,service_status,calls_enabled) VALUES('customer-b','customer_controlled_v1','active',1)")
db.execute("""
INSERT INTO avr_customer_memberships(
 membership_id,customer_id,membership_key,status,stripe_customer_id,stripe_subscription_id,stripe_price_id,amount_cents
) VALUES ('membership-b1','customer-b','membership_essential','active','cus_test_b','sub_b1','price_essential',3900)
""")
db.execute("""
INSERT OR IGNORE INTO avr_customer_memberships(
 membership_id,customer_id,membership_key,status,stripe_customer_id,stripe_subscription_id,stripe_price_id,amount_cents
) VALUES ('membership-b2','customer-b','membership_growth','active','cus_test_b','sub_b2','price_growth',8900)
""")
assert db.execute("SELECT COUNT(*) FROM avr_customer_memberships WHERE customer_id='customer-b'").fetchone()[0] == 1
db.execute("""
INSERT INTO avr_customer_billing_conflicts(conflict_id,customer_id,conflict_type,stripe_subscription_id,existing_membership_id,details_json)
VALUES ('conflict-b2','customer-b','multiple_memberships','sub_b2','membership-b1','{}')
""")
db.execute("UPDATE avr_customer_billing_profiles SET service_status='suspended',calls_enabled=0 WHERE customer_id='customer-b'")
assert db.execute("SELECT service_status,calls_enabled FROM avr_customer_billing_profiles WHERE customer_id='customer-b'").fetchone() == ("suspended", 0)
db.execute("""
UPDATE avr_customer_billing_profiles
SET service_status='active',calls_enabled=1
WHERE customer_id='customer-a'
AND NOT EXISTS(SELECT 1 FROM avr_customer_memberships WHERE customer_id='customer-a' AND status IN ('active','trialing'))
""")
assert db.execute("SELECT service_status,calls_enabled FROM avr_customer_billing_profiles WHERE customer_id='customer-a'").fetchone() == ("active", 1)

# Add-on and recurring bundle entitlements cannot be duplicated for the same customer.
db.execute("""
INSERT INTO avr_minute_bundle_subscriptions(
 bundle_subscription_id,customer_id,catalog_key,stripe_customer_id,stripe_subscription_id,stripe_price_id,status
) VALUES ('bundle-sub-1','customer-a','minutes_50_recurring','cus_test_a','sub_bundle_1','price_bundle_1','active')
""")
try:
    db.execute("""
    INSERT INTO avr_minute_bundle_subscriptions(
     bundle_subscription_id,customer_id,catalog_key,stripe_customer_id,stripe_subscription_id,stripe_price_id,status
    ) VALUES ('bundle-sub-2','customer-a','minutes_50_recurring','cus_test_a','sub_bundle_2','price_bundle_1','active')
    """)
    raise AssertionError("Duplicate active recurring bundle unexpectedly allowed")
except sqlite3.IntegrityError:
    pass

db.execute("""
INSERT INTO avr_customer_addon_entitlements(
 entitlement_id,customer_id,catalog_key,status,stripe_subscription_id
) VALUES ('addon-1','customer-a','addon_sms_management','active','sub_addon_1')
""")
try:
    db.execute("""
    INSERT INTO avr_customer_addon_entitlements(
     entitlement_id,customer_id,catalog_key,status,stripe_subscription_id
    ) VALUES ('addon-2','customer-a','addon_sms_management','active','sub_addon_2')
    """)
    raise AssertionError("Duplicate active add-on unexpectedly allowed")
except sqlite3.IntegrityError:
    pass
try:
    db.execute("""
    INSERT INTO avr_customer_addon_entitlements(
     entitlement_id,customer_id,catalog_key,status,stripe_subscription_id
    ) VALUES ('addon-3','customer-a','addon_priority_support','active','sub_addon_1')
    """)
    raise AssertionError("Duplicate add-on Stripe subscription ID unexpectedly allowed")
except sqlite3.IntegrityError:
    pass

# Pending Checkout locks prevent concurrent duplicate memberships, recurring bundles and add-ons.
expires = "2099-01-01T00:00:00.000Z"
db.execute("""
INSERT INTO avr_billing_checkout_intents(
 intent_id,customer_id,intent_type,membership_key,bundle_key,idempotency_key,price_snapshot_json,consent_snapshot_json,terms_version,expires_at
) VALUES ('intent-membership-1','customer-a','membership_and_bundle','membership_essential','minutes_50','idem-membership-1','{}','{}','test-v1',?)
""", (expires,))
try:
    db.execute("""
    INSERT INTO avr_billing_checkout_intents(
     intent_id,customer_id,intent_type,membership_key,bundle_key,idempotency_key,price_snapshot_json,consent_snapshot_json,terms_version,expires_at
    ) VALUES ('intent-membership-2','customer-a','membership_and_bundle','membership_growth','minutes_100','idem-membership-2','{}','{}','test-v1',?)
    """, (expires,))
    raise AssertionError("Second pending membership Checkout unexpectedly allowed")
except sqlite3.IntegrityError:
    pass

db.execute("""
INSERT INTO avr_billing_checkout_intents(
 intent_id,customer_id,intent_type,bundle_key,idempotency_key,price_snapshot_json,consent_snapshot_json,terms_version,expires_at
) VALUES ('intent-recurring-1','customer-a','recurring_bundle','minutes_100_recurring','idem-recurring-1','{}','{}','test-v1',?)
""", (expires,))
try:
    db.execute("""
    INSERT INTO avr_billing_checkout_intents(
     intent_id,customer_id,intent_type,bundle_key,idempotency_key,price_snapshot_json,consent_snapshot_json,terms_version,expires_at
    ) VALUES ('intent-recurring-2','customer-a','recurring_bundle','minutes_100_recurring','idem-recurring-2','{}','{}','test-v1',?)
    """, (expires,))
    raise AssertionError("Second pending recurring bundle Checkout unexpectedly allowed")
except sqlite3.IntegrityError:
    pass

db.execute("""
INSERT INTO avr_billing_checkout_intents(
 intent_id,customer_id,intent_type,addon_key,idempotency_key,price_snapshot_json,consent_snapshot_json,terms_version,expires_at
) VALUES ('intent-addon-1','customer-a','addon','addon_priority_support','idem-addon-1','{}','{}','test-v1',?)
""", (expires,))
try:
    db.execute("""
    INSERT INTO avr_billing_checkout_intents(
     intent_id,customer_id,intent_type,addon_key,idempotency_key,price_snapshot_json,consent_snapshot_json,terms_version,expires_at
    ) VALUES ('intent-addon-2','customer-a','addon','addon_priority_support','idem-addon-2','{}','{}','test-v1',?)
    """, (expires,))
    raise AssertionError("Second pending add-on Checkout unexpectedly allowed")
except sqlite3.IntegrityError:
    pass

# New consent event types are accepted and append-only.
for event_type in ("addon_selected", "recurring_addon_opt_in", "addon_canceled", "recurring_bundle_canceled", "membership_canceled", "membership_paused", "membership_resumed"):
    db.execute("""
    INSERT INTO avr_billing_consent_events(event_id,customer_id,event_type,affirmative_action,actor_type)
    VALUES (?,?,?,'Recorded test event','system')
    """, (f"consent-{event_type}", "customer-a", event_type))

# Consent evidence is append-only.
db.execute("""
INSERT INTO avr_billing_consent_events(event_id,customer_id,event_type,affirmative_action,actor_type)
VALUES ('consent-1','customer-a','recurring_bundle_opt_in','Customer checked the recurring bundle opt-in','customer')
""")
for sql in (
    "UPDATE avr_billing_consent_events SET affirmative_action='changed' WHERE event_id='consent-1'",
    "DELETE FROM avr_billing_consent_events WHERE event_id='consent-1'",
):
    try:
        db.execute(sql)
        raise AssertionError("Consent evidence mutation unexpectedly allowed")
    except sqlite3.IntegrityError:
        pass

print(f"PASS: {len(catalog)} draft catalog rows; no live prices; legacy customer and commission untouched; membership, bundle, add-on and pending-checkout uniqueness; second-based balance; append-only ledger/consent.")
