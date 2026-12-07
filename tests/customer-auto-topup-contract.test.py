#!/usr/bin/env python3
"""Static contract checks for customer-authorized Star69AI minute auto top-up."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
worker = (root / "cloudflare/platform-worker.js").read_text()
client = (root / "client/client.js").read_text()
html = (root / "client/index.html").read_text()
schema = (root / "cloudflare/schema.sql").read_text()
migration = (root / "cloudflare/migrations/20261207_customer_auto_topup_enablement.sql").read_text()
pricing_migration = (root / "cloudflare/migrations/20261207_three_plan_deferred_go_live_billing.sql").read_text()

checks = {
    "settings API is customer scoped": '"/api/client/billing/customer-controlled/auto-topup"' in worker,
    "off-session Stripe confirmation is explicit": 'off_session:"true"' in worker and 'confirm:"true"' in worker,
    "only saved default cards are used": "saved_default_payment_method_required" in worker and "invoice_settings?.default_payment_method" in worker and 'paymentMethod.type!=="card"' in worker,
    "monthly spend cap enforced": "monthly_limit_cents" in worker and "monthly_limit_reached" in worker,
    "ambiguous Stripe outcomes retain a spend reservation": "paymentRequestStarted" in worker and "payment_result_unknown" in worker,
    "customer chooses threshold": "[25,50,100,200]" in worker,
    "customer chooses one of three packages": '["minutes_100","minutes_300","minutes_600"]' in worker,
    "top-up rate is 33 cents per base minute": "baseMinutes*33" in worker,
    "600+ minute 10 percent bonus": "baseMinutes>=600?Math.floor(baseMinutes*0.10):0" in worker,
    "failed payments disable auto top-up": "SET enabled=0,current_month_spent_cents=MAX(0,current_month_spent_cents-?)" in worker,
    "payment success credits through the Minute Vault ledger": 'ev.type==="payment_intent.succeeded"' in worker and "creditCustomerControlledBundle" in worker,
    "payment failure and authentication events are handled": "payment_intent.payment_failed" in worker and "payment_intent.canceled" in worker and "payment_intent.requires_action" in worker,
    "auto top-up checks after settled call usage": 'processCustomerAutoTopup(env,customerId,"call_settlement")' in worker,
    "customer can disable auto top-up": 'if(p.enabled===false)' in worker and "avr_customer_auto_topup_events" in worker,
    "dashboard has customer authorization controls": 'id="cc-auto-topup-consent"' in html and 'id="cc-auto-topup-save"' in html,
    "dashboard loads and saves customer settings": '"/api/client/billing/customer-controlled/auto-topup"' in client,
    "settings table is represented in schema": "CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_settings" in schema,
    "attempt ledger is represented in migration": "CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_attempts" in migration,
    "consent audit ledger is represented in migration": "CREATE TABLE IF NOT EXISTS avr_customer_auto_topup_events" in migration,
    "consent audit is append-only": "avr_customer_auto_topup_events_no_update" in migration and "avr_customer_auto_topup_events_no_delete" in migration,
    "exact authorization is retained": "consentText:" in worker and "consent_version" in worker,
    "flat bundle rate and live Stripe prices are migrated": "amount_cents=3300" in pricing_migration and "amount_cents=9900" in pricing_migration and "amount_cents=19800" in pricing_migration and "price_1Uk5YGHY3UnchZwdaKVNKOKO" in pricing_migration,
    "600-minute bundle grants the 10 percent bonus": "bonus_threshold_minutes" in pricing_migration and "bonus_percent" in pricing_migration,
}
failed = [name for name, ok in checks.items() if not ok]
for name, ok in checks.items():
    print(("PASS" if ok else "FAIL") + " " + name)
if failed:
    raise SystemExit(f"{len(failed)} contract check(s) failed: {', '.join(failed)}")
print(f"PASS all {len(checks)} automatic top-up contract checks")
