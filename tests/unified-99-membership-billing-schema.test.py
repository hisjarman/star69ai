#!/usr/bin/env python3
"""SQLite smoke tests for the draft unified $99 membership billing migration."""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MIGRATION = ROOT / "cloudflare" / "migrations" / "20261202_unified_99_membership_billing.sql"
ALLOWANCE_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261203_included_monthly_allowances.sql"
RESERVATION_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261204_call_reservation_source_split.sql"
PREPAID_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261205_prepaid_membership_catalog.sql"
ALLOWANCE_POLICY_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261206_400_minute_expiring_allowance.sql"
COURTESY_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261206_customer_courtesy_buffer.sql"
BUNDLE_PRICING_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261206_minute_bundle_prices_auto_topup.sql"
BUNDLE_EXPIRY_MIGRATION = ROOT / "cloudflare" / "migrations" / "20261207_minute_vault_12_month_expiry.sql"
WORKER = ROOT / "cloudflare" / "platform-worker.js"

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
db.executescript(ALLOWANCE_POLICY_MIGRATION.read_text(encoding="utf-8"))
db.executescript(COURTESY_MIGRATION.read_text(encoding="utf-8"))
db.executescript(BUNDLE_PRICING_MIGRATION.read_text(encoding="utf-8"))
db.executescript(BUNDLE_EXPIRY_MIGRATION.read_text(encoding="utf-8"))

catalog = db.execute("""
SELECT catalog_key,item_type,amount_cents,minutes_granted,status,is_public,
       stripe_product_id,stripe_price_id
FROM avr_billing_catalog ORDER BY sort_order
""").fetchall()
assert len(catalog) == 8, catalog
membership = [row for row in catalog if row[1] == "membership"]
bundles = [row for row in catalog if row[1] == "minute_bundle"]
assert [(r[0], r[2], r[3], r[4], r[5]) for r in membership] == [
    ("membership_standard", 9900, 400, "draft", 0),
    ("membership_prepaid_6", 49500, 400, "retired", 0),
    ("membership_prepaid_12", 99000, 400, "retired", 0),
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
    ("minutes_100", 4900, 100),
    ("minutes_300", 12900, 300),
    ("minutes_600", 23400, 600),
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

# Purchased bundle credits expire 12 months after purchase and are allocated by FIFO lot.
bundle_columns = {r[1] for r in db.execute("PRAGMA table_info(avr_minute_bundle_purchases)")}
assert {"expires_at", "available_seconds", "reserved_seconds", "consumed_seconds", "expired_seconds"} <= bundle_columns
allocation_columns = {r[1] for r in db.execute("PRAGMA table_info(avr_minute_bundle_reservations)")}
assert {"call_id", "purchase_id", "customer_id", "reserved_seconds", "status"} <= allocation_columns
assert db.execute("SELECT status,is_public FROM avr_billing_catalog WHERE catalog_key='membership_prepaid_6'").fetchone() == ("retired", 0)
assert "no longer available for purchase" in db.execute("SELECT description FROM avr_billing_catalog WHERE catalog_key='membership_prepaid_6'").fetchone()[0]
assert all("12 months after successful purchase" in row[0] for row in db.execute("SELECT description FROM avr_billing_catalog WHERE item_type='minute_bundle' AND minutes_granted IN (100,300,600)").fetchall())
db.execute("INSERT INTO avr_minute_balances(customer_id,available_seconds) VALUES('legacy-customer',6000)")
db.execute("""INSERT INTO avr_minute_bundle_purchases
(purchase_id,customer_id,catalog_key,purchase_type,idempotency_key,minutes_granted,seconds_granted,amount_cents,status,purchased_at,metadata_json,expires_at,available_seconds)
VALUES('bundle-expiry-test','legacy-customer','minutes_100','one_time','bundle-expiry-test',100,6000,4900,'paid','2026-01-01T00:00:00Z','{}','2026-12-01T00:00:00Z',6000)""")
db.execute("""UPDATE avr_minute_bundle_purchases
SET expired_seconds=expired_seconds+available_seconds,available_seconds=0
WHERE purchase_id='bundle-expiry-test' AND expires_at<='2026-12-07T00:00:00Z'""")
db.execute("UPDATE avr_minute_balances SET available_seconds=MAX(0,available_seconds-6000) WHERE customer_id='legacy-customer'")
assert db.execute("SELECT available_seconds,expired_seconds FROM avr_minute_bundle_purchases WHERE purchase_id='bundle-expiry-test'").fetchone() == (0,6000)
assert db.execute("SELECT available_seconds FROM avr_minute_balances WHERE customer_id='legacy-customer'").fetchone()[0] == 0
# Reserved credits that cross expiry are not restored on release.
db.execute("""UPDATE avr_minute_bundle_purchases SET reserved_seconds=3000,expires_at='2026-12-01T00:00:00Z' WHERE purchase_id='bundle-expiry-test'""")
db.execute("""INSERT INTO avr_minute_bundle_reservations(call_id,purchase_id,customer_id,reserved_seconds,status)
VALUES('call-expired','bundle-expiry-test','legacy-customer',3000,'reserved')""")
db.execute("""UPDATE avr_minute_bundle_purchases SET reserved_seconds=MAX(0,reserved_seconds-3000),expired_seconds=expired_seconds+3000
WHERE purchase_id='bundle-expiry-test' AND expires_at<='2026-12-07T00:00:00Z'""")
db.execute("""UPDATE avr_minute_bundle_reservations SET status='expired' WHERE call_id='call-expired'""")
assert db.execute("SELECT reserved_seconds,expired_seconds,available_seconds FROM avr_minute_bundle_purchases WHERE purchase_id='bundle-expiry-test'").fetchone() == (0,9000,0)
assert db.execute("SELECT status FROM avr_minute_bundle_reservations WHERE call_id='call-expired'").fetchone()[0] == "expired"

# Verify the Worker implements expiry, source priority and safe handling of reservations
# that cross a billing boundary. This guards against reverting to the former carry-forward hook.
worker = WORKER.read_text(encoding="utf-8")
# Execute the exact purchase INSERT embedded in the Worker to catch placeholder/schema drift.
purchase_start = worker.index('INSERT OR IGNORE INTO avr_minute_bundle_purchases(')
purchase_end = worker.index('").bind(', purchase_start)
purchase_sql = worker[purchase_start:purchase_end]
assert purchase_sql.count("?") == 23, purchase_sql
db.execute(purchase_sql, (
    "bundle-credit-test", "legacy-customer", "minutes_100", "one_time",
    None, None, None, None, None, None, "stripe-event-test", "bundle-credit-test-key",
    100, 6000, 4900, "usd", "2026-12-07T00:00:00Z", "{}",
    "2026-12-07T00:00:00Z", "2026-12-07T00:00:00Z",
    "2027-12-07T00:00:00Z", 6000, 0
))
assert db.execute("SELECT expires_at,available_seconds,reserved_seconds,consumed_seconds,expired_seconds FROM avr_minute_bundle_purchases WHERE purchase_id='bundle-credit-test'").fetchone() == ("2027-12-07T00:00:00Z",6000,0,0,0)
assert "carryForwardCustomerControlledIncludedMinutes" not in worker
assert "async function expireCustomerControlledBundles" in worker
assert "minute_bundle_reservations" in worker
assert "minute_bundle_reservation_allocation_missing" in worker
assert "addTwelveMonthsIso" in worker
assert "expiresAt=addTwelveMonthsIso(now)" in worker
assert "ORDER BY expires_at,purchased_at,created_at" in worker
assert "if(minutes!==400)return null;" in worker
assert "Number(catalog.minutes_granted)!==400" in worker
assert "Math.min(balance.includedAvailableSeconds,requested)" in worker
assert "bundleReserved=requested-includedReserved" in worker
assert "status='active' AND ends_at<=?" in worker
assert "status='active' AND ends_at>? THEN available_seconds+? ELSE available_seconds END" in worker
assert "included-expiry:" in worker
assert "included-expired-release:" in worker
assert "included-settlement-expiry:" in worker

# Exercise the expiry and late-release rules with the same state transitions:
# the available allowance expires, an in-flight reservation remains reserved,
# and releasing it after the boundary cannot restore it.
db.executescript("""
CREATE TABLE expiry_sim (
  period_id TEXT PRIMARY KEY, starts_at TEXT NOT NULL, ends_at TEXT NOT NULL,
  granted_seconds INTEGER NOT NULL, available_seconds INTEGER NOT NULL,
  reserved_seconds INTEGER NOT NULL, consumed_seconds INTEGER NOT NULL,
  status TEXT NOT NULL
);
INSERT INTO expiry_sim VALUES
 ('expired-release','2026-12-01T00:00:00Z','2026-12-06T00:00:00Z',24000,12000,3000,9000,'active'),
 ('expired-settle','2026-12-01T00:00:00Z','2026-12-06T00:00:00Z',24000,4000,1000,19000,'active'),
 ('current-period','2026-12-06T00:00:00Z','2027-01-06T00:00:00Z',24000,10000,2000,12000,'active');
""")
now = "2026-12-06T00:00:00Z"
for period_id in ("expired-release", "expired-settle"):
    row = db.execute("SELECT available_seconds FROM expiry_sim WHERE period_id=?", (period_id,)).fetchone()
    db.execute("""
      UPDATE expiry_sim SET available_seconds=0,status='expired'
      WHERE period_id=? AND status='active' AND ends_at<=? AND available_seconds=?
    """, (period_id, now, row[0]))
# Late release: reserved seconds are removed but never restored to an expired period.
db.execute("""
  UPDATE expiry_sim
  SET available_seconds=CASE WHEN status='active' AND ends_at>? THEN available_seconds+? ELSE available_seconds END,
      reserved_seconds=MAX(0,reserved_seconds-?)
  WHERE period_id='expired-release'
""", (now, 3000, 3000))
assert db.execute("SELECT available_seconds,reserved_seconds,status FROM expiry_sim WHERE period_id='expired-release'").fetchone() == (0, 0, "expired")
# Late settlement: actual usage is charged to the reservation; unused reserved seconds expire.
db.execute("""
  UPDATE expiry_sim
  SET available_seconds=CASE WHEN status='active' AND ends_at>? THEN available_seconds+? ELSE available_seconds END,
      reserved_seconds=MAX(0,reserved_seconds-1000),
      consumed_seconds=consumed_seconds+400
  WHERE period_id='expired-settle'
""", (now, 600))
assert db.execute("SELECT available_seconds,reserved_seconds,consumed_seconds,status FROM expiry_sim WHERE period_id='expired-settle'").fetchone() == (0, 0, 19400, "expired")
# A current paid period remains spendable and can restore a released reservation.
db.execute("""
  UPDATE expiry_sim
  SET available_seconds=CASE WHEN status='active' AND ends_at>? THEN available_seconds+? ELSE available_seconds END,
      reserved_seconds=MAX(0,reserved_seconds-?)
  WHERE period_id='current-period'
""", (now, 2000, 2000))
assert db.execute("SELECT available_seconds,reserved_seconds,status FROM expiry_sim WHERE period_id='current-period'").fetchone() == (12000, 0, "active")

print("PASS: 400-minute catalog, expiring included allowance, 12-month purchased Minute Vault, FIFO allocation and boundary-safe reservations.")

# Minute-only usage protection: every customer has an isolated wallet, calls reserve
# included minutes first and purchased bundles second, and Retell receives a hard
# per-call duration no greater than the customer's reserved balance.
assert "function subscriptionOverageCap(_customer)" in worker
assert 'return 0;' in worker[worker.index("function subscriptionOverageCap"):worker.index("async function reserveSubscriptionCall")]
assert 'automatic_overages_not_offered_minute_bundles_only' in worker
assert 'if(!agentId||(incoming.agent_id&&String(incoming.agent_id).trim()!==agentId))return {call_inbound:{reject:true}};' in worker
assert 'if(requested<1)return 0;' in worker
assert 'if(reservedMs<60000)return {call_inbound:{reject:true}};' in worker
assert 'Math.min(reservedMs,maxCallDurationMs)' in worker
assert 'Math.min(reservedMs,shieldSettings.maxCallDurationMinutes*60000)' in worker
assert 'Math.min(balance.includedAvailableSeconds,requested)' in worker
assert 'bundleReserved=requested-includedReserved' in worker
assert 'billing_type=\'one_time\'' in worker
assert 'recurring_minute_bundles_not_offered' in worker
assert 'overageEnabled:false,overageCapCents:0,autoBundleRenewalEnabled:false' in worker

minute_only_migration = (ROOT / "cloudflare" / "migrations" / "20261206_minute_bundle_only_billing.sql").read_text(encoding="utf-8")
assert "overage_enabled=0" in minute_only_migration
assert "overage_cap_cents=0" in minute_only_migration
assert "auto_bundle_renewal_enabled=0" in minute_only_migration

print("PASS: customer-isolated minute reservations, exact agent/number mapping, one-time bundles only, and no automatic overage.")


# Five-minute company-funded courtesy pool: customer and paid-period isolated.
reservation_columns = {r[1] for r in db.execute("PRAGMA table_info(avr_minute_reservations)")}
assert {"courtesy_period_key", "courtesy_reserved_seconds"} <= reservation_columns
courtesy_columns = {r[1] for r in db.execute("PRAGMA table_info(avr_customer_courtesy_periods)")}
assert {"customer_id", "period_key", "remaining_seconds", "reserved_seconds", "consumed_seconds"} <= courtesy_columns
worker_reserve_start = worker.index("async function reserveCustomerControlledCall(")
worker_reserve_end = worker.index("async function settleCustomerControlledCall(", worker_reserve_start)
worker_reserve = worker[worker_reserve_start:worker_reserve_end]
assert "const courtesyCandidate=Math.min(300,Math.max(0,maxSeconds-requested));" in worker_reserve
assert "remaining_seconds-reserved_seconds>=?" in worker_reserve
assert "if(requested+courtesyReserved<60)return 0;" in worker_reserve
assert "return (requested+courtesyReserved)*1000;" in worker_reserve
assert worker_reserve.index("if(requested<1)return 0;") < worker_reserve.index("const courtesyCandidate=")
assert "AND changes()=1" in worker_reserve
settle_start = worker.index("async function settleCustomerControlledCall(")
settle_end = worker.index("async function creditCustomerControlledBundle(", settle_start)
settle = worker[settle_start:settle_end]
assert "courtesyUsed=Math.min(courtesyReserved,Math.max(0,actual-reserved))" in settle
assert "remaining_seconds=MAX(0,remaining_seconds-?)" in settle
assert "disputedSeconds:excess" in settle
release_start = worker.index("async function releaseCustomerControlledReservation(")
release_end = worker.index("async function expireCustomerControlledReservations(", release_start)
release = worker[release_start:release_end]
assert "reserved_seconds=MAX(0,reserved_seconds-?)" in release
assert "avr_customer_courtesy_periods" in release
assert "if(reservedMs<60000)return {call_inbound:{reject:true}};" in worker
assert "max_call_duration_ms:Math.min(reservedMs,maxCallDurationMs)" in worker

# Concurrent calls share one 300-second pool; the second cannot claim the first call's allocation.
db.execute("INSERT INTO avr_customer_courtesy_periods(customer_id,period_key,remaining_seconds,reserved_seconds,consumed_seconds,created_at,updated_at) VALUES('cust-a','period-a',300,0,0,'now','now')")
first = db.execute("UPDATE avr_customer_courtesy_periods SET reserved_seconds=reserved_seconds+180 WHERE customer_id='cust-a' AND period_key='period-a' AND remaining_seconds-reserved_seconds>=180").rowcount
second = db.execute("UPDATE avr_customer_courtesy_periods SET reserved_seconds=reserved_seconds+180 WHERE customer_id='cust-a' AND period_key='period-a' AND remaining_seconds-reserved_seconds>=180").rowcount
assert (first, second) == (1, 0)
db.execute("UPDATE avr_customer_courtesy_periods SET remaining_seconds=remaining_seconds-120,reserved_seconds=reserved_seconds-180,consumed_seconds=consumed_seconds+120 WHERE customer_id='cust-a' AND period_key='period-a'")
assert db.execute("SELECT remaining_seconds,reserved_seconds,consumed_seconds FROM avr_customer_courtesy_periods WHERE customer_id='cust-a' AND period_key='period-a'").fetchone() == (180, 0, 120)
db.execute("INSERT INTO avr_customer_courtesy_periods(customer_id,period_key,remaining_seconds,reserved_seconds,consumed_seconds,created_at,updated_at) VALUES('cust-b','period-a',300,0,0,'now','now')")
assert db.execute("SELECT remaining_seconds FROM avr_customer_courtesy_periods WHERE customer_id='cust-b' AND period_key='period-a'").fetchone()[0] == 300
stale_start = worker.index("async function expireCustomerControlledReservations(")
stale_end = worker.index("async function reserveCustomerControlledCall(", stale_start)
stale_reservations = worker[stale_start:stale_end]
assert "Keep stale reservations held for reconciliation" in stale_reservations
assert "releaseCustomerControlledReservation" not in stale_reservations
assert "retell_call_end_reconciliation_required" in stale_reservations
auto_columns = {row[1] for row in db.execute("PRAGMA table_info(avr_customer_auto_topup_settings)")}
assert {"enabled", "catalog_key", "threshold_minutes", "monthly_limit_cents", "bonus_percent", "consented_at", "last_attempt_at"} <= auto_columns
attempt_columns = {row[1] for row in db.execute("PRAGMA table_info(avr_customer_auto_topup_attempts)")}
assert {"idempotency_key", "base_minutes", "bonus_minutes", "total_minutes", "amount_cents", "status"} <= attempt_columns
assert db.execute("SELECT COUNT(*) FROM avr_customer_auto_topup_settings").fetchone()[0] == 0
print("PASS: courtesy reserve, 400-minute expiry, revised bundles and disabled auto-top-up schema.")

# Customer-facing offer consistency: 400 minutes, one-time setup, first three
# standard integrations included, and the three revised minute bundle prices.
pricing_copy = (ROOT / "pricing.html").read_text(encoding="utf-8").lower()
terms_copy = (ROOT / "terms.html").read_text(encoding="utf-8").lower()
portal_copy = (ROOT / "client" / "index.html").read_text(encoding="utf-8").lower()
assert "400 voice minutes included every paid month" in pricing_copy
assert "$69 one-time setup" in pricing_copy
assert "first three supported standard integrations" in pricing_copy
assert "up to three supported standard integrations" in terms_copy
assert "100 minutes for $39" in terms_copy
assert "300 minutes for $117" in terms_copy
assert "600 minutes for $234" in terms_copy
assert "50 minutes for $24.50" not in terms_copy
assert "your $99 membership includes 400 voice minutes each paid month" in portal_copy
assert 'id="cc-checkout-summary"' in portal_copy
assert "a separate $69 paypal setup payment must be confirmed" in (ROOT / "client" / "client.js").read_text(encoding="utf-8").lower()
assert "200 included minutes" not in portal_copy
assert "a $69 monthly setup fee" not in portal_copy

spec_copy = (ROOT / "docs" / "UNIFIED_99_MEMBERSHIP_BILLING_IMPLEMENTATION.md").read_text(encoding="utf-8").lower()
assert "$69 one-time setup" in spec_copy
assert "first three supported standard integrations" in spec_copy
assert "300 company-funded seconds" in spec_copy
assert "never automatically released" in spec_copy
assert "100 minutes | $39" in spec_copy
assert "300 minutes | $117" in spec_copy
assert "600 minutes + 60 bonus | $234" in spec_copy
assert "10% bonus minutes" in spec_copy


# Active accounts without a paid-onboarding row can still pay the one-time $69 setup fee.
# The ledger is additive, customer-scoped, PayPal-only, and allows only one pending order.
setup_fee_migration = ROOT / "cloudflare" / "migrations" / "20261207_customer_setup_fee_payments.sql"
db.executescript(setup_fee_migration.read_text(encoding="utf-8"))
setup_columns = {r[1] for r in db.execute("PRAGMA table_info(avr_customer_setup_fee_payments)")}
assert {"payment_id", "customer_id", "amount_cents", "currency", "status", "paypal_order_id", "paypal_capture_id", "idempotency_key", "paid_at"} <= setup_columns
db.execute("""
INSERT INTO avr_customer_setup_fee_payments
(payment_id,customer_id,amount_cents,currency,status,idempotency_key)
VALUES ('setup-one','legacy-customer',6900,'usd','pending','setup-key-one')
""")
try:
    db.execute("""
    INSERT INTO avr_customer_setup_fee_payments
    (payment_id,customer_id,amount_cents,currency,status,idempotency_key)
    VALUES ('setup-two','legacy-customer',6900,'usd','pending','setup-key-two')
    """)
    raise AssertionError("A customer received two simultaneous pending setup-fee orders")
except sqlite3.IntegrityError:
    pass
db.execute("UPDATE avr_customer_setup_fee_payments SET status='paid',paypal_capture_id='capture-one' WHERE payment_id='setup-one'")
db.execute("""
INSERT INTO avr_customer_setup_fee_payments
(payment_id,customer_id,amount_cents,currency,status,idempotency_key)
VALUES ('setup-two','legacy-customer',6900,'usd','pending','setup-key-two')
""")
try:
    db.execute("""
    INSERT INTO avr_customer_setup_fee_payments
    (payment_id,customer_id,amount_cents,currency,status,idempotency_key)
    VALUES ('setup-three','legacy-customer',6800,'usd','pending','setup-key-three')
    """)
    raise AssertionError("A non-$69 setup payment was accepted")
except sqlite3.IntegrityError:
    pass

client_js = (ROOT / "client" / "client.js").read_text(encoding="utf-8")
client_html = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
assert 'if(path==="/api/client/billing/customer-controlled/setup-payment/start"&&req.method==="POST")' in worker
assert 'if(path==="/api/client/billing/customer-controlled/setup-payment/capture"&&req.method==="POST")' in worker
assert "createCustomerSetupFeeOrder" in worker and "captureCustomerSetupFeeOrder" in worker
assert "setupPaymentAvailable" in worker and "setupFeePaid" in worker
assert 'id="cc-pay-setup-fee"' in client_html
assert "/api/client/billing/customer-controlled/setup-payment/start" in client_js
assert "/api/client/billing/customer-controlled/setup-payment/capture" in client_js
assert "cc_setup_payment" in client_js

print("PASS: active-account $69 PayPal setup payment, idempotent pending-order guard and customer-controlled membership unlock.")
