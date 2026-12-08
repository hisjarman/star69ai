from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
client = (ROOT / "client/client.js").read_text(encoding="utf-8")
portal = (ROOT / "client/index.html").read_text(encoding="utf-8")
terms = (ROOT / "terms.html").read_text(encoding="utf-8")
faq = (ROOT / "faq.html").read_text(encoding="utf-8")

# Public onboarding: one subscription-mode Checkout Session carries both
# the recurring monthly plan and the one-time $69.69 setup line item.
public_checkout = worker[worker.index("async function createPublicStripeSession"):worker.index("async function publicOnboardingAuth")]
assert "const setupFeeCents=Number(customer.setup_fee_paid)===1||onboarding.setup_status===\"paid\"?0:6969;" in public_checkout
assert 'mode:"subscription"' in public_checkout
assert '"line_items[0][price]":catalog.stripe_price_id' in public_checkout
assert 'params["line_items[1][price_data][unit_amount]"]=String(setupFeeCents)' in public_checkout
assert 'params["line_items[1][price_data][product_data][name]"]="One-time managed receptionist setup"' in public_checkout
assert '"metadata[setup_fee_cents]":String(setupFeeCents)' in public_checkout
assert "initialDueNowCents:Number(catalog.amount_cents)+setupFeeCents" in public_checkout
assert "trial_end" not in public_checkout
assert '"payment_method_types[0]"' not in public_checkout  # Let Stripe apply enabled dynamic methods.

# Client-controlled first membership checkout uses the same combined invoice.
controlled = worker[worker.index("async function createCustomerControlledCheckout"):worker.index("async function createCustomerControlledAddonCheckout")]
assert "const setupFeePaid=membership?await customerHasPaidSetupFee(env,customer):Number(customer.setup_fee_paid)===1;" in controlled
assert "const setupFeeCents=membership&&!setupFeePaid?6969:0;" in controlled
assert "async function customerHasPaidSetupFee(env,customer)" in worker
assert "const initialDueNowCents=(membership?Number(membership.amount_cents||0):0)+setupFeeCents+bundleAmountCents;" in controlled
assert 'params["line_items["+nextLineIndex+"][price_data][unit_amount]"]=String(setupFeeCents)' in controlled
assert '"metadata[setup_fee_cents]":String(setupFeeCents)' in controlled
assert "paypal_setup_payment_required_before_subscription" not in controlled

# Successful Checkout payment records both the membership and setup fee.
webhook = worker[worker.index('if((ev.type==="checkout.session.completed"||ev.type==="checkout.session.async_payment_succeeded")&&customerId)'):worker.index('if(ev.type?.startsWith("customer.subscription."))')]
assert "setup_status='paid'" in webhook
assert "SET setup_fee_paid=1" in webhook

# PayPal order verification must match the exact $69.69 USD setup amount.
assert "Number(amount?.value)!==69.69" in worker
assert "amountCents=6969" in worker

# No new standalone PayPal setup-fee route remains available.
assert 'setup_fee_is_collected_with_first_membership_checkout' in worker
onboarding_next = worker[worker.index("async function resumePublicCheckout"):worker.index("async function publicCheckoutStatus")]
assert 'if(ob.plan_payment_provider==="stripe"&&ob.plan_payment_status!=="paid")' in onboarding_next
assert "createPublicPaypalOrder" not in onboarding_next

# First payment is immediate; the renewal clock is moved to 30 days after LIVE.
go_live_start = worker.index('const goLiveMatch=path.match')
go_live_end = worker.index('trialEndEpoch=nowEpoch+30*86400', go_live_start)
go_live = worker[go_live_end-1800:go_live_end+500]
assert "trialEndEpoch=nowEpoch+30*86400" in go_live
assert 'params["subscription_data[metadata][deferred_billing_start]"]' in controlled
assert "billing_clock_started_at" in worker

# Customer sees the combined amount before authorizing the charge.
assert "setupFeeCents=monthly&&!setupFeePaid?6969:0" in client
assert "due=amount+bundleAmount+setupFeeCents" in client
assert "Includes the one-time $69.69 managed setup fee in this same secure checkout." in client
assert "Single secure payment: $69.69 setup + first month" in client
assert "first monthly plan payment" in portal and "secure checkout" in portal
assert "one-time $69.69 setup fee together with their first monthly membership payment in a single secure checkout" in terms
assert "collected together in one secure checkout" in faq
assert "PayPal" not in terms and "PayPal" not in faq and "PayPal" not in portal

print("PASS: setup fee is $69.69 and first recurring plan invoice remains deferred until LIVE.")
