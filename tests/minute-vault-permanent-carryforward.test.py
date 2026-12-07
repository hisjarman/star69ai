from pathlib import Path

worker = Path("cloudflare/platform-worker.js").read_text(encoding="utf-8")
pricing = Path("pricing.html").read_text(encoding="utf-8")
checkout = Path("checkout.html").read_text(encoding="utf-8")
portal = Path("client/index.html").read_text(encoding="utf-8")
portal_js = Path("client/client.js").read_text(encoding="utf-8")
terms = Path("terms.html").read_text(encoding="utf-8")
fair_pricing = Path("fair-pricing.html").read_text(encoding="utf-8")

# Call Shield remains fail-closed and only explicit allow decisions are idempotently allowed.
screen_start = worker.index("async function screenInboundCaller(")
screen_end = worker.index("async function retellInboundWebhook(", screen_start)
screen = worker[screen_start:screen_end]
assert 'blocked:prior.decision!=="allowed"' in screen
assert 'blocked:duplicate?.decision!=="allowed"' in screen
assert 'return {blocked:true,reason:"screening_unavailable"}' in screen
assert 'if(screening.blocked)return {call_inbound:{reject:true}};' in worker

# Legacy minute-bank behavior remains governed by legacy agreements.
assert "const banked=isCurrent?(active&&Number(row.finalized||0)===0?0:Math.max(0,included-used)):Math.max(0,included-used);" in worker
assert "Math.floor(Math.max(0,included-used)*0.5)" not in worker
assert "async function forfeitMinuteVault(" in worker
forfeit_start = worker.index("async function forfeitMinuteVault(")
forfeit_end = worker.index("async function customerControlledBillingProfile(", forfeit_start)
forfeit = worker[forfeit_start:forfeit_end]
assert "preserved_on_service_end" in forfeit
assert "balancePreserved:true" in forfeit
assert "DELETE FROM avr_minute_vault_periods" not in forfeit

# New customer-controlled included minutes are 400 per paid period and expire.
assert "if(minutes!==400)return null;" in worker
expiry_start = worker.index("async function expireCustomerControlledIncludedPeriods(")
expiry_end = worker.index("async function carryForwardCustomerControlledIncludedMinutes(", expiry_start)
expiry = worker[expiry_start:expiry_end]
assert "status='expired',available_seconds=0" in expiry
assert "included-expiry:" in expiry
assert "await carryForwardCustomerControlledIncludedMinutes(env,customerId,grant.periodKey)" not in worker
assert "carry_forward_out" not in worker and "carry_forward_in" not in worker
assert "CASE WHEN status='active' AND ends_at>? THEN ? ELSE 0 END" in worker

# Purchased Minute Vault credits remain distinct and do not expire at the paid-month boundary.
assert "async function creditCustomerControlledBundle(" in worker
assert "avr_minute_bundle_purchases" in worker
assert "avr_minute_balances" in worker

# Customer-facing pricing reflects 400 expiring included minutes and permanent purchased minutes.
for text in (pricing, checkout, portal, terms, fair_pricing):
    assert "200 included voice minutes" not in text
    assert "unused included minutes carry forward without a cap or expiration" not in text.lower()
assert "400 AI voice minutes every paid month" in pricing
assert "Included minutes expire at the end of each paid billing cycle" in pricing
assert "Purchased minutes never expire" in pricing
assert "100 minutes" in pricing and "$49" in pricing
assert "300 minutes" in pricing and "$129" in pricing
assert "600 minutes" in pricing and "$234" in pricing
assert "10% bonus" in pricing
assert "400 included voice minutes" in checkout
assert "100/$49" in checkout and "300/$129" in checkout and "600/$234" in checkout
assert "Included minutes expire at the end of each paid billing cycle" in portal
assert "Purchased minutes never expire" in portal
assert "includedNextGrantAt" in portal_js
assert "tax" not in pricing.lower() and "tax" not in fair_pricing.lower()

print("PASS: Call Shield fail-closed behavior, legacy Minute Vault protections, 400-minute included expiry, purchased-minute permanence and new public pricing.")
