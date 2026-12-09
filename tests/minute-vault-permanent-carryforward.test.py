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

# Legacy plans retain their prior carry-forward behavior, but the unified $99/400-minute
# membership does not bank unused included minutes into a later paid period.
assert 'const includedExpires=c.plan_key==="membership_99"||Number(c.included_minutes)===400;' in worker
assert "const banked=includedExpires?0:(isCurrent?(active&&Number(row.finalized||0)===0?0:Math.max(0,included-used)):Math.max(0,included-used));" in worker
assert "Math.floor(Math.max(0,included-used)*0.5)" not in worker
assert "if(!active)return {balanceMinutes:0" not in worker

# Legacy vault records are preserved at cancellation/closure.
forfeit_start = worker.index("async function forfeitMinuteVault(")
forfeit_end = worker.index("async function customerControlledBillingProfile(", forfeit_start)
forfeit = worker[forfeit_start:forfeit_end]
assert "preserved_on_service_end" in forfeit
assert "balancePreserved:true" in forfeit
assert "DELETE FROM avr_minute_vault_periods" not in forfeit

# New $99 membership included minutes expire at the end of their own paid period.
expiry_start = worker.index("async function expireCustomerControlledIncludedPeriods(")
expiry_end = worker.index("async function customerControlledBalance(", expiry_start)
expiry = worker[expiry_start:expiry_end]
assert "status='active' AND ends_at<=?" in expiry
assert "status='expired'" in expiry
assert "included-expiry:" in expiry
assert "return expiredSeconds;" in expiry
assert "carryForwardCustomerControlledIncludedMinutes" not in worker
assert "await expireCustomerControlledIncludedPeriods(env,customerId);" in worker
assert "for(let index=0;index<=monthIndex;index++)" in worker, "all paid months in a prepaid term must be granted"

balance_start = worker.index("async function customerControlledBalance(")
balance_end = worker.index("async function releaseCustomerControlledReservation(", balance_start)
balance_fn = worker[balance_start:balance_end]
assert "status='active'" in balance_fn
assert "await expireCustomerControlledIncludedPeriods(env,customerId);" in balance_fn
assert balance_fn.index("grantCustomerControlledIncludedAllowance") < balance_fn.index("expireCustomerControlledIncludedPeriods")

# Calls reserve included allowance first, then purchased credits. Boundary releases
# restore purchased credits but never resurrect an expired included allowance.
assert "Math.min(balance.includedAvailableSeconds,requested)" in worker
assert "bundleReserved=requested-includedReserved" in worker
assert "CASE WHEN status='active' AND ends_at>? THEN available_seconds+? ELSE available_seconds END" in worker
release_start = worker.index("async function releaseCustomerControlledReservation(")
release_end = worker.index("async function expireCustomerControlledReservations(", release_start)
release_fn = worker[release_start:release_end]
assert "await expireCustomerControlledIncludedPeriods(env,row.customer_id);" in release_fn
settle_start = worker.index("async function settleCustomerControlledCall(")
settle_end = worker.index("async function creditCustomerControlledBundle(", settle_start)
settle_fn = worker[settle_start:settle_end]
assert "await expireCustomerControlledIncludedPeriods(env,customerId);" in settle_fn
assert "included-expired-release:" in release_fn
assert "included-settlement-expiry:" in settle_fn
assert "includedNextGrantAt" in worker and "includedNextResetAt" not in worker

# Customer-facing copy distinguishes monthly included minutes from purchased credits,
# which never expire under the December 8, 2026 approved model.
for text in (pricing, portal, terms, checkout_html, get_started, fair_pricing):
    assert "unused included minutes carry forward" not in text.lower()
    assert "never expire" in text.lower()
    assert "do not roll over" in text.lower() or "no rollover" in text.lower()
assert "purchased and bonus minutes never expire" in pricing.lower()
assert "purchased and bonus minutes never expire" in checkout_html.lower()
assert "purchased and bonus minute vault minutes never expire" in portal.lower()
assert "purchased minutes" in terms.lower() and "never expire" in terms.lower()
assert "any whole-minute quantity at $0.33 per minute" in pricing
assert "more than 600 base minutes" in pricing
topup_section = pricing.split('id="minute-bundles"',1)[1].split("</section>",1)[0]
assert "$39" not in topup_section and "$0.39" not in topup_section
assert "canceled" in pricing.lower()
assert "async function expireCustomerControlledBundles" in worker
assert "minute_bundle_reservations" in worker
assert "minute_bundle_reservation_allocation_missing" in worker
assert "addTwelveMonthsIso" not in worker
assert "ORDER BY expires_at,purchased_at,created_at" in worker
assert "await expireCustomerControlledBundles(env,customerId);" in worker
assert "includedNextGrantAt" in portal_js
assert "monthly included minutes reset" in portal.lower()
assert "monthly included minutes reset" in terms.lower()
assert "100/$39" not in checkout_html and "300/$117" not in checkout_html and "600/$234" not in checkout_html
assert "100 minutes $39" not in get_started and "300 minutes $117" not in get_started and "600 minutes $234" not in get_started
assert "100 minutes" not in fair_pricing and "300 minutes" not in fair_pricing and "600 minutes" not in fair_pricing
assert "tax" not in pricing.lower() and "tax" not in fair_pricing.lower()

print("Minute Vault permanent purchased-credit balance and Call Shield fail-closed contract checks passed.")
