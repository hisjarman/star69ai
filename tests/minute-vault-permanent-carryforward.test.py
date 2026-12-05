from pathlib import Path

worker = Path("cloudflare/platform-worker.js").read_text(encoding="utf-8")
pricing = Path("pricing.html").read_text(encoding="utf-8")
checkout = Path("checkout.js").read_text(encoding="utf-8")
portal = Path("client/index.html").read_text(encoding="utf-8")
portal_js = Path("client/client.js").read_text(encoding="utf-8")
terms = Path("terms.html").read_text(encoding="utf-8")
checkout_html = Path("checkout.html").read_text(encoding="utf-8")
get_started = Path("get-started.html").read_text(encoding="utf-8")
fair_pricing = Path("fair-pricing.html").read_text(encoding="utf-8")

# Call Shield: only an explicit allow decision is idempotently allowed.
screen_start = worker.index("async function screenInboundCaller(")
screen_end = worker.index("async function retellInboundWebhook(", screen_start)
screen = worker[screen_start:screen_end]
assert 'blocked:prior.decision!=="allowed"' in screen
assert 'blocked:duplicate?.decision!=="allowed"' in screen
assert 'return {blocked:true,reason:"screening_unavailable"}' in screen
assert 'if(screening.blocked)return {call_inbound:{reject:true}};' in worker

# Legacy included-minute bank: all unused minutes carry forward, not 50%.
assert "const banked=isCurrent?(active&&Number(row.finalized||0)===0?0:Math.max(0,included-used)):Math.max(0,included-used);" in worker
assert "isCurrent&&active&&Number(row.finalized||0)===0?0:1" in worker
assert "Math.floor(Math.max(0,included-used)*0.5)" not in worker
assert "if(!active)return {balanceMinutes:0" not in worker

# Legacy vault records are preserved at cancellation/closure.
forfeit_start = worker.index("async function forfeitMinuteVault(")
forfeit_end = worker.index("async function customerControlledBillingProfile(", forfeit_start)
forfeit = worker[forfeit_start:forfeit_end]
assert "preserved_on_service_end" in forfeit
assert "balancePreserved:true" in forfeit
assert "DELETE FROM avr_minute_vault_periods" not in forfeit

# New included minutes never expire. Old paid periods are carried into the
# current period before reservation so the existing one-period reservation
# schema cannot silently lose balances split across multiple periods.
expiry_start = worker.index("async function expireCustomerControlledIncludedPeriods(")
expiry_end = worker.index("async function carryForwardCustomerControlledIncludedMinutes(", expiry_start)
expiry = worker[expiry_start:expiry_end]
assert "return 0;" in expiry
assert "UPDATE avr_included_minute_periods" not in expiry
assert "carry_forward_out" in worker and "carry_forward_in" in worker
assert "if(grant){nextGrantAt=grant.endsAt;await carryForwardCustomerControlledIncludedMinutes(env,customerId,grant.periodKey);}" in worker
assert "for(let index=0;index<=monthIndex;index++)" in worker, "all paid months in a prepaid term must be granted"

balance_start = worker.index("async function customerControlledBalance(")
balance_end = worker.index("async function releaseCustomerControlledReservation(", balance_start)
balance_fn = worker[balance_start:balance_end]
assert "status='active'" in balance_fn
assert "ends_at>strftime" not in balance_fn

# Reservations can use carried balances after their original paid-month end.
assert "WHERE customer_id=? AND status='active' AND available_seconds>=? ORDER BY starts_at DESC LIMIT 1" in worker
assert "ip.status='active' AND ip.available_seconds>=?" in worker
assert "includedNextGrantAt" in worker and "includedNextResetAt" not in worker

# Customer-facing pricing and order terms must match the approved policy.
for text in (pricing, checkout, portal, terms, checkout_html, get_started, fair_pricing):
    assert "unused included minutes reset" not in text.lower()
    assert "do not roll over" not in text.lower()
assert "$24.50" in pricing and "$0.49 per minute" in pricing
assert "without a cap or expiration" in pricing.lower()
assert "including after membership cancellation" in pricing.lower()
assert "includedNextGrantAt" in portal_js
assert "carry forward without a cap or expiration" in portal.lower()
assert "carry forward without a cap or time-based expiration" in terms.lower()
assert "50/$24.50" in checkout_html and "2,500/$475" in checkout_html
assert "50 minutes $24.50" in get_started and "2,500 minutes $475" in get_started
assert "$24.50" in fair_pricing and "$475" in fair_pricing
assert "tax" not in pricing.lower() and "tax" not in fair_pricing.lower()

print("Minute Vault permanent carry-forward and Call Shield fail-closed contract checks passed.")
