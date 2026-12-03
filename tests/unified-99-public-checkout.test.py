from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
checkout_html = (ROOT / "checkout.html").read_text(encoding="utf-8")
checkout_js = (ROOT / "checkout.js").read_text(encoding="utf-8")
get_started = (ROOT / "get-started.html").read_text(encoding="utf-8")
worker = (ROOT / "cloudflare" / "platform-worker.js").read_text(encoding="utf-8")

# Public checkout is now a demo request, never a legacy-plan payment form.
assert 'id="paid-checkout-form"' in checkout_html
assert 'name="billingPreference"' in checkout_html
assert 'name="privacyAccepted"' in checkout_html
assert "/api/demo-requests" in checkout_js
assert "/api/public/checkout/start" not in checkout_js
assert "200 included voice minutes" in checkout_html
assert "$99/month" in checkout_html
assert "$69 one-time setup" in checkout_html
assert "$495" in checkout_html and "$990" in checkout_html
assert "50/$25" in checkout_html and "1,200/$250" in checkout_html
assert "discoveryComplete=true" in checkout_js
assert 'p.privacyConsent=data.get("privacyAccepted")==="on"' in checkout_js
assert "legacy_public_checkout_disabled_use_demo_request" in worker

# The full guided onboarding page must show the same single-membership model.
assert "Starter — $149/month" not in get_started
assert "Growth — $249/month" not in get_started
assert "Pro — $399/month" not in get_started
assert "$99/month" in get_started
assert "$69 one-time setup" in get_started
assert "$495 upfront" in get_started and "$990 upfront" in get_started
assert "200 voice minutes" in get_started

print("Unified public checkout and guided onboarding assertions passed.")
# New unified-membership accounts are isolated from legacy automatic overages.
assert 'membership_99:{name:"Star69AI Membership",price:99,minutes:200' in worker
assert 'customer?.plan_key==="membership_99"' in worker
assert 'unified_membership_overage_disabled' in worker
assert 'if(customer?.plan_key==="membership_99")return 0' in worker
assert 'automatic_overages_not_available_for_unified_membership' in worker
assert "VALUES(?,?,?,?,?,'pending','membership_99'," in worker
assert "plan_key='membership_99',included_minutes=200" in worker
assert "overageRate:null,overageCapPercent:0" in worker

# New-customer billing must use one $99 / 200-minute membership, with PayPal setup first.
assert 'price:99,minutes:200,priceEnv:"STRIPE_PRICE_MEMBERSHIP_MONTHLY"' in worker
assert 'six_month:49500,annual:99000' in worker
assert 'const setupCents=cadence==="monthly"?6900:0' in worker
assert 'amountCents=6900' in worker
assert 'const expectedSetupCents=6900' in worker
assert 'const base=6900,discount=0,reason="none"' in worker
assert 'const initialStatus=paymentProvider==="stripe"?"awaiting_setup":"awaiting_plan_payment"' in worker
assert 'if(ob.setup_status==="pending"&&ob.plan_payment_status!=="paid"&&ob.plan_payment_provider==="stripe")' in worker
assert 'if(ob.plan_payment_provider==="stripe"&&ob.setup_status==="paid"&&ob.plan_payment_status!=="paid")' in worker
assert 'if(fresh.plan_payment_provider==="stripe"&&fresh.billing_cadence==="monthly"&&fresh.setup_status!=="paid")' in worker
assert 'paypal_setup_payment_required_before_subscription' in worker
assert 'const paymentSteps=monthly?[["PayPal setup payment confirmed",setupPaid],["Monthly membership payment confirmed",paid]]' in (ROOT / "client" / "client.js").read_text(encoding="utf-8")
dashboard = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
assert 'data-plan="membership_99">Star69AI Membership · $99/month' in dashboard
assert 'Starter · $149' not in dashboard and 'Growth · $249' not in dashboard and 'Pro · $399' not in dashboard
assert 'The $99/month membership is paid through Stripe after your one-time $69 setup fee is confirmed by PayPal.' in dashboard
assert 'subscription_payment_required_first' not in worker
assert "Complete your $99/month membership checkout to activate service." in (ROOT / "client" / "client.js").read_text(encoding="utf-8")
assert "setup_fee" in worker and "/api/public/checkout/resume" in (ROOT / "client" / "client.js").read_text(encoding="utf-8")
assert "amountCents=9900" not in worker
assert "expectedSetupCents=9900" not in worker
assert 'const setupCents=cadence==="monthly"?9900:0' not in worker
assert "six_month:67050" not in worker and "annual:116220" not in worker
