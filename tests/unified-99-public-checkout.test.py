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
assert "400 included voice minutes" in checkout_html
assert "unused included minutes expire at the end of each paid billing period" in checkout_html.lower()
assert "purchased minute vault credits expire 12 months after purchase" in checkout_html.lower()
assert "$99/month" in checkout_html
assert "$69 one-time setup" in checkout_html
assert "$495" not in checkout_html and "$990" not in checkout_html
assert "100/$39" in checkout_html and "300/$117" in checkout_html and "600/$234" in checkout_html
assert "discoveryComplete=true" in checkout_js
assert 'p.privacyConsent=data.get("privacyAccepted")==="on"' in checkout_js
assert "legacy_public_checkout_disabled_use_demo_request" in worker
assert 'if(path==="/api/public/checkout/capture"&&req.method==="POST")return json({error:"legacy_public_checkout_retired"},410,origin,env)' in worker
assert 'if(path==="/api/public/checkout/status"&&req.method==="GET")return json({error:"legacy_public_checkout_retired"},410,origin,env)' in worker

# The full guided onboarding page must show the same single-membership model.
assert "Starter — $149/month" not in get_started
assert "Growth — $249/month" not in get_started
assert "Pro — $399/month" not in get_started
assert "$99/month" in get_started
assert "$69 setup fee" in get_started
assert "$495 upfront" not in get_started and "$990 upfront" not in get_started
assert "400 voice minutes" in get_started
assert "unused included minutes expire at the end of each paid monthly period" in get_started.lower()
assert "purchased minute vault credits expire 12 months after purchase" in get_started.lower()
assert "100 minutes $39" in get_started and "300 minutes $117" in get_started and "600 minutes $234" in get_started

print("Unified public checkout and guided onboarding assertions passed.")
# All membership customers are minute-bundle only; no automatic overage capacity or invoice path.
assert 'membership_99:{name:"Star69AI Membership",price:99,minutes:400' in worker
assert "function subscriptionOverageCap(_customer)" in worker
assert 'automatic_overages_not_offered_minute_bundles_only' in worker
assert 'async function billSubscriptionOverage' not in worker
assert 'async function sendOverageProtectionNotice' not in worker
assert 'function subscriptionOverageCap(_customer)' in worker
assert 'if(requested<1)return 0;' in worker
assert 'if(requested+courtesyReserved<60)return 0;' in worker
assert 'if(reservedMs<60000)return {call_inbound:{reject:true}};' in worker
assert 'overageEnabled:false,overageCapCents:0,autoBundleRenewalEnabled:false' in worker
# Legacy avr_customers.plan_key CHECK only permits starter/growth/pro; the new membership must use NULL + 400 minutes.
assert "plan_key=CASE WHEN ? IN ('flex','membership_99') THEN NULL" in worker
assert "plan_key=CASE WHEN plan_key='membership_99' OR ?='membership_99' THEN NULL" in worker
assert "OR (plan_key IS NULL AND included_minutes=400) OR ?='membership_99' THEN 400" in worker
assert "VALUES(?,?,?,?,?,'pending',NULL," in worker
assert "plan_key=NULL,included_minutes=400" in worker
assert "overageRate:null,overageCapPercent:0" in worker

# New-customer billing must use one $99 / 400-minute membership, with PayPal setup first.
assert 'price:99,minutes:400,priceEnv:"STRIPE_PRICE_MEMBERSHIP_MONTHLY"' in worker
assert 'six_month:49500,annual:99000' in worker
assert 'const setupCents=cadence==="monthly"?6900:0' in worker
assert 'amountCents=6900' in worker
assert 'const expectedSetupCents=6900' in worker
assert 'const base=6900,discount=0,reason="none"' in worker
assert 'const initialStatus=paymentProvider==="stripe"?"awaiting_setup":"awaiting_plan_payment"' in worker
assert 'if(ob.setup_status==="pending"&&ob.plan_payment_status!=="paid"&&ob.plan_payment_provider==="stripe")' in worker
assert 'if(ob.plan_payment_provider==="stripe"&&ob.setup_status==="paid"&&ob.plan_payment_status!=="paid")' in worker
assert 'if(ob.plan_payment_provider==="stripe"&&ob.billing_cadence==="monthly")' in worker
assert 'if(ob.setup_status!=="paid")throw Error("paypal_setup_payment_required_before_subscription")' in worker
assert 'paypal_setup_payment_required_before_subscription' in worker
# Stripe checkout follows the PayPal setup capture and must not bill the $69 twice.
assert 'const setupFeeCents=0; // $69 setup is collected and verified by PayPal before Stripe membership checkout.' in worker
assert "paypal_order_purpose='setup_fee' AND setup_status='paid' AND paypal_capture_id IS NOT NULL" in worker
assert 'Star69AI one-time setup' not in worker
assert 'line_items["+nextLineIndex+"][price_data][unit_amount]' not in worker
assert 'const paymentSteps=monthly?[["PayPal setup payment confirmed",setupPaid],["Monthly membership payment confirmed",paid]]' in (ROOT / "client" / "client.js").read_text(encoding="utf-8")
dashboard = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
assert 'id="customer-controlled-billing-panel"' in dashboard
assert 'Your $99 membership includes 400 voice minutes each paid month.' in dashboard
assert "unused included minutes expire at the end of that paid billing period" in dashboard.lower()
assert "purchased minute vault credits expire 12 months after purchase" in dashboard.lower()
assert 'data-plan="starter"' not in dashboard and 'data-plan="growth"' not in dashboard and 'data-plan="pro"' not in dashboard
assert 'id="legacy-plan-billing-panel"' not in dashboard
assert 'id="flex-wallet-panel"' not in dashboard
assert 'id="customer-addon-marketplace-items"' in dashboard
client_js = (ROOT / "client" / "client.js").read_text(encoding="utf-8")
assert 'if(legacyUsage)legacyUsage.hidden=true' in client_js and 'if(legacyBilling)legacyBilling.hidden=true' in client_js
assert 'const restoreLegacy=(state={})=>' in client_js
assert 'if(legacyBilling)legacyBilling.hidden=false' not in client_js
assert 'if(flexPanel)flexPanel.hidden=false' not in client_js
assert 'data-addon-buy' in client_js
assert 'quoteItems' not in worker and 'quoteItems' not in client_js
assert 'customer-controlled/quote-request' not in worker
assert "status='active' AND is_public=1" in worker
assert '/api/public/checkout/resume' not in client_js
assert 'subscription_payment_required_first' not in worker
assert "Continue to the $99/month membership checkout through Stripe." in (ROOT / "client" / "client.js").read_text(encoding="utf-8")
assert "setup_fee" in worker and "/api/public/checkout/resume" not in (ROOT / "client" / "client.js").read_text(encoding="utf-8")
assert "amountCents=9900" not in worker
assert 'customerControlledBillingEnabled(env)' in worker
assert 'item_type=\'recurring_addon\' AND billing_type=\'recurring\'' in worker
assert 'active_customer_account_required' in worker
assert 'async function customerEligibleForCustomerControlledBilling' in worker
assert "demo_approved=1 AND setup_status IN ('pending','paid','not_required')" in worker
assert 'await maybeProvisionPaidOnboarding(env,onboardingId)' in worker
assert 'setupFeePaid=!!setupPayment||!!setupInvoice' in worker
assert 'setupFeePaid' in worker
assert "lower(admin_note) LIKE '%paypal%'" in worker
assert 'metadata[avr_paid_onboarding_id]' in worker
assert 'billingModel:"customer_controlled_v1"' in worker
assert 'legacy_plan_checkout_retired' in worker
assert 'legacy_public_subscription_checkout_retired' in worker
assert 'legacy_flex_wallet_retired' in worker
assert 'stripeMode:' in worker
assert 'paypalMode:' in worker
assert "expectedSetupCents=9900" not in worker
assert 'const setupCents=cadence==="monthly"?9900:0' not in worker
assert "six_month:67050" not in worker and "annual:116220" not in worker

# Public pricing and legal copy must match the approved single-membership offer.
home = (ROOT / "index.html").read_text(encoding="utf-8")
fair = (ROOT / "fair-pricing.html").read_text(encoding="utf-8")
faq = (ROOT / "faq.html").read_text(encoding="utf-8")
terms = (ROOT / "terms.html").read_text(encoding="utf-8")
assert "$99/month" in home and "$69 setup fee" in home and "$495" not in home and "$990" not in home
assert "$149/month" not in fair and "$249/month" not in fair and "$399/month" not in fair
assert "No automatic overages" in fair and "400 AI voice minutes" in fair
assert "75%" not in fair and "50% of unused included minutes" not in fair
get_started = (ROOT / "get-started.html").read_text(encoding="utf-8")
assert "$69 setup fee" in get_started and "$495" not in get_started and "$990" not in get_started
assert "$99 one-time setup fee" not in get_started
assert "$69" in faq and "$99" in faq and "3FORFREE" not in faq
assert "$149/month" not in terms and "$249/month" not in terms and "$399/month" not in terms
assert "automatic top-up is off by default" in terms.lower() and "does not charge automatic overage fees" in terms.lower()


# PayPal prepaid terms must be represented in the customer-controlled membership
# model, not only in legacy avr_customers.plan_key/current_period_end fields.
prepaid_migration = (ROOT / "cloudflare" / "migrations" / "20261207_paypal_prepaid_membership_terms.sql").read_text(encoding="utf-8")
assert "CREATE TABLE IF NOT EXISTS avr_prepaid_membership_terms" in prepaid_migration
assert "paypal_order_id TEXT NOT NULL UNIQUE" in prepaid_migration
assert "paypal_capture_id TEXT NOT NULL UNIQUE" in prepaid_migration
assert "prepaid_months INTEGER NOT NULL CHECK(prepaid_months IN (6,12))" in prepaid_migration
assert "async function recordCustomerControlledPrepaidMembership" in worker
assert "await recordCustomerControlledPrepaidMembership(env,ob,capture,orderId,expectedCents)" in worker
assert "SET service_status='active',calls_enabled=0,updated_by_type='system'" in worker
assert "billing_model='customer_controlled_v1'" in worker
assert "LEFT JOIN avr_prepaid_membership_terms pt ON pt.membership_id=m.membership_id" in worker
assert "COALESCE(pt.starts_at,m.current_period_start)" in worker
assert "COALESCE(pt.prepaid_months,m.interval_count)" in worker
assert "pt.status='active' AND pt.ends_at>" in worker
assert "pt.membership_id=m.membership_id AND pt.status='active'" in worker

# Exercise the additive prepaid-term migration and its payment-reference uniqueness.
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys=ON")
db.executescript("""
CREATE TABLE avr_customers(id TEXT PRIMARY KEY);
CREATE TABLE avr_customer_memberships(membership_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES avr_customers(id));
""")
db.executescript(prepaid_migration)
db.execute("INSERT INTO avr_customers(id) VALUES('customer-test')")
db.execute("INSERT INTO avr_customer_memberships(membership_id,customer_id) VALUES('paypal-capture-test','customer-test')")
db.execute("""INSERT INTO avr_prepaid_membership_terms
(term_id,customer_id,membership_id,payment_provider,paypal_order_id,paypal_capture_id,amount_cents,currency,prepaid_months,starts_at,ends_at,status,idempotency_key)
VALUES('term-test','customer-test','paypal-capture-test','paypal','ORDER-TEST','CAPTURE-TEST',49500,'usd',6,'2026-12-03T00:00:00Z','2027-06-03T00:00:00Z','active','paypal-prepaid:CAPTURE-TEST')""")
assert db.execute("SELECT prepaid_months,amount_cents,status FROM avr_prepaid_membership_terms").fetchone() == (6,49500,"active")
try:
    db.execute("""INSERT INTO avr_prepaid_membership_terms
    (term_id,customer_id,membership_id,payment_provider,paypal_order_id,paypal_capture_id,amount_cents,currency,prepaid_months,starts_at,ends_at,status,idempotency_key)
    VALUES('term-duplicate','customer-test','paypal-capture-test','paypal','ORDER-OTHER','CAPTURE-TEST',49500,'usd',6,'2026-12-03T00:00:00Z','2027-06-03T00:00:00Z','active','paypal-prepaid:CAPTURE-TEST-2')""")
    raise AssertionError("duplicate PayPal capture was accepted")
except sqlite3.IntegrityError:
    pass
db.close()

# Stripe refund/dispute reconciliation is implemented but remains gated until
# the matching webhook event types are enabled and test-mode scenarios pass.
payment_adjustment_migration = (ROOT / "cloudflare" / "migrations" / "20261208_stripe_bundle_payment_adjustments.sql").read_text(encoding="utf-8")
assert "CREATE TABLE IF NOT EXISTS avr_minute_bundle_payment_adjustments" in payment_adjustment_migration
assert "source_event_id TEXT NOT NULL UNIQUE" in payment_adjustment_migration
assert "CREATE TABLE IF NOT EXISTS avr_stripe_dispute_cases" in payment_adjustment_migration
assert 'async function applyCustomerControlledBundleRefund' in worker
assert 'async function handleStripeDisputeEvent' in worker
assert 'if(ev.type==="charge.refunded")await applyCustomerControlledBundleRefund(env,ev,o)' in worker
assert 'ev.type==="charge.dispute.created"||ev.type==="charge.dispute.closed"' in worker
assert '"stripe_refund_needs_review"' in worker
assert 'reconciliationRequired:true' in worker and "service_status='suspended',calls_enabled=0" in worker
assert '"stripe_dispute_created"' in worker and '"stripe_dispute_"+outcome' in worker

db2 = sqlite3.connect(":memory:")
db2.execute("PRAGMA foreign_keys=ON")
db2.executescript("""
CREATE TABLE avr_customers(id TEXT PRIMARY KEY);
CREATE TABLE avr_minute_bundle_purchases(purchase_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES avr_customers(id));
""")
db2.executescript(payment_adjustment_migration)
db2.execute("INSERT INTO avr_customers(id) VALUES('customer-test')")
db2.execute("INSERT INTO avr_minute_bundle_purchases(purchase_id,customer_id) VALUES('purchase-test','customer-test')")
db2.execute("""INSERT INTO avr_minute_bundle_payment_adjustments
(adjustment_id,purchase_id,customer_id,adjustment_type,external_reference,source_event_id,amount_cents,reversed_seconds,idempotency_key,status)
VALUES('adjust-test','purchase-test','customer-test','refund','ch-test','evt-test',2500,3000,'stripe:refund:evt-test','applied')""")
assert db2.execute("SELECT reversed_seconds FROM avr_minute_bundle_payment_adjustments WHERE source_event_id='evt-test'").fetchone() == (3000,)
try:
    db2.execute("""INSERT INTO avr_minute_bundle_payment_adjustments
    (adjustment_id,purchase_id,customer_id,adjustment_type,external_reference,source_event_id,amount_cents,reversed_seconds,idempotency_key,status)
    VALUES('adjust-duplicate','purchase-test','customer-test','refund','ch-test','evt-test',2500,3000,'stripe:refund:evt-test-2','applied')""")
    raise AssertionError("duplicate Stripe refund event was accepted")
except sqlite3.IntegrityError:
    pass
db2.close()



# Customer account lifecycle: cancellation, portable export and explicit deletion request.
lifecycle_migration = (ROOT / "cloudflare" / "migrations" / "20261209_account_lifecycle_requests.sql").read_text(encoding="utf-8")
client_dashboard = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
client_script = (ROOT / "client" / "client.js").read_text(encoding="utf-8")
assert "CREATE TABLE IF NOT EXISTS avr_account_lifecycle_requests" in lifecycle_migration
assert "request_type IN ('membership_cancel','account_deletion')" in lifecycle_migration
assert "status IN ('pending','processing','completed','rejected','needs_review')" in lifecycle_migration
assert "avr_account_lifecycle_one_open_request_idx" in lifecycle_migration
assert "fulfillment_evidence TEXT" in lifecycle_migration
assert 'path==="/api/client/billing/cancel-membership"' in worker
assert 'cancel_at_period_end:"true"' in worker
assert 'subscriptions?customer="+encodeURIComponent(c.stripe_customer_id)+"&status=all&limit=100' in worker
assert 'UPDATE avr_minute_bundle_subscriptions SET cancel_at_period_end=1' in worker
assert 'stripe_cancellation_not_confirmed' in worker
assert 'path==="/api/client/account/export"' in worker
assert 'callIntelligence:callIntelligence.results||[]' in worker
assert 'path==="/api/client/account/deletion-request"' in worker
assert 'account_email_confirmation_mismatch' in worker
assert 'account_deletion_confirmation_phrase_required' in worker
assert 'owner_account_deletion_requires_support' in worker
assert 'UPDATE avr_customers SET status=\'suspended\'' in worker
assert 'UPDATE avr_customer_billing_profiles SET service_status=\'suspended\',calls_enabled=0' in worker
assert 'status:"needs_review"' in worker
assert 'Your data has not yet been erased' in worker
assert 'id="cancel-membership"' in client_dashboard
assert 'id="export-account-data"' in client_dashboard
assert 'id="account-delete-form"' in client_dashboard
assert 'DELETE MY ACCOUNT' in client_dashboard
assert 'api("/api/client/account/deletion-request"' in client_script
assert 'api("/api/client/account/export")' in client_script
assert 'api("/api/client/billing/cancel-membership"' in client_script

# Exercise lifecycle queue constraints, foreign keys and open-request uniqueness.
lifecycle_db = sqlite3.connect(":memory:")
lifecycle_db.execute("PRAGMA foreign_keys=ON")
lifecycle_db.execute("CREATE TABLE avr_customers(id TEXT PRIMARY KEY)")
lifecycle_db.executescript(lifecycle_migration)
lifecycle_db.execute("INSERT INTO avr_customers(id) VALUES('customer-lifecycle-test')")
lifecycle_db.execute("""INSERT INTO avr_account_lifecycle_requests
(request_id,customer_id,clerk_user_id,request_type,status,requested_email,idempotency_key)
VALUES('cancel-1','customer-lifecycle-test','user-1','membership_cancel','completed','client@example.com','cancel-key-1')""")
lifecycle_db.execute("""INSERT INTO avr_account_lifecycle_requests
(request_id,customer_id,clerk_user_id,request_type,status,requested_email,idempotency_key)
VALUES('delete-1','customer-lifecycle-test','user-1','account_deletion','needs_review','client@example.com','delete-key-1')""")
try:
    lifecycle_db.execute("""INSERT INTO avr_account_lifecycle_requests
    (request_id,customer_id,clerk_user_id,request_type,status,requested_email,idempotency_key)
    VALUES('delete-2','customer-lifecycle-test','user-1','account_deletion','pending','client@example.com','delete-key-2')""")
    raise AssertionError("second open deletion request was accepted")
except sqlite3.IntegrityError:
    pass
assert lifecycle_db.execute("SELECT status FROM avr_account_lifecycle_requests WHERE request_id='delete-1'").fetchone() == ("needs_review",)
lifecycle_db.close()

assert "avr_account_lifecycle_requests dlr WHERE dlr.customer_id=avr_customers.id" in worker
assert "dlr.status IN ('pending','processing','needs_review')" in worker
assert 'customer.status!=="active"' in worker

assert "async function assertCustomerNotDeleting" in worker
assert "await assertCustomerNotDeleting(env,c)" in worker
assert "await assertCustomerNotDeleting(env,customer)" in worker
assert "account_deletion_pending" in worker

admin_dashboard = (ROOT / "admin" / "index.html").read_text(encoding="utf-8")
admin_script = (ROOT / "admin" / "admin.js").read_text(encoding="utf-8")
assert 'path==="/api/admin/account-lifecycle"' in worker
assert 'account_deletion_request_status_updated' in worker
assert 'data-tab="account-lifecycle"' in admin_dashboard
assert 'id="admin-account-lifecycle"' in admin_dashboard
assert 'async function loadAccountLifecycleAdmin()' in admin_script
assert 'api("/api/admin/account-lifecycle")' in admin_script

assert "deletion_fulfillment_confirmation_and_evidence_required" in worker
assert 'status==="completed"&&(!confirm(' in admin_script
assert 'fulfillmentEvidence,confirmErasure:status==="completed"' in admin_script
assert "Fulfillment checklist" in (ROOT / "docs" / "ACCOUNT_LIFECYCLE_FULFILLMENT_RUNBOOK.md").read_text(encoding="utf-8")

assert 'stripe_pending_subscription_cancel_not_confirmed' in worker
assert 'stripe_checkout_session_id FROM avr_billing_checkout_intents WHERE customer_id=? AND status=\'pending\'' in worker
assert 'account_deletion_requested' in worker
assert 'idempotencyKey:"account-deletion-request/"+requestId' in worker

privacy_notice = (ROOT / "privacy.html").read_text(encoding="utf-8")
terms_notice = (ROOT / "terms.html").read_text(encoding="utf-8")
assert "Effective December 4, 2026" in privacy_notice
assert "The request is not instant erasure" in privacy_notice
assert "Effective December 7, 2026" in terms_notice
assert "Canceling a subscription does not delete the customer account" in terms_notice

assert "customerProfileAnonymized:status===" in worker
assert "business_name='Deleted account',contact_name=NULL" in worker
assert "requested_email=CASE WHEN ?='completed' THEN 'deleted'" in worker
assert "saved payment methods" in (ROOT / "docs" / "ACCOUNT_LIFECYCLE_FULFILLMENT_RUNBOOK.md").read_text(encoding="utf-8")

assert 'await assertCustomerNotDeleting(env,customer);' in worker
assert 'UPDATE avr_paid_onboardings SET public_token_hash=NULL,updated_at=? WHERE customer_id=?' in worker

assert 'account_deletion_completed' in worker
assert 'finalNoticeSent' in worker

assert "notificationAddress:status===" in worker
assert "Send the final notice manually to" in admin_script

# Manual minute bundles are one-time purchases. Optional automatic top-up remains
# off by default and is not exposed until its Stripe lifecycle is implemented.
assert "No automatic overages or surprise usage charges" in dashboard
assert "Unused monthly included minutes expire at the end of each paid billing period" in dashboard
assert "Purchased Minute Vault credits expire 12 months after purchase" in dashboard
assert "I authorize Star69AI to charge my saved card automatically" not in dashboard
assert "Add card for automatic overage" not in dashboard
assert "Automatic minute-bundle renewal is not offered" in dashboard
assert "No automatic overages or surprise usage charges" in client_js
assert "/api/client/overage-payment-method/setup" not in client_js
assert 'if(bundleMode!=="one_time")throw Error("recurring_minute_bundles_not_offered")' in worker
assert "billing_type='one_time'" in worker
assert "async function billSubscriptionOverage" not in worker
assert "async function sendOverageProtectionNotice" not in worker

print("Minute-only customer-facing billing assertions passed.")


# Runtime checkout.js copy must match the published 400-minute expiry policy.
checkout_script = (ROOT / "checkout.js").read_text(encoding="utf-8")
assert "400 included voice minutes each paid month" in checkout_script
assert "$69 one-time setup applies" in checkout_script
assert "unused included minutes expire at the end of each paid billing period" in checkout_script.lower()
assert "purchased minute vault credits expire 12 months after purchase" in checkout_script.lower()
assert "200 included" not in checkout_script.lower()
assert "carry forward without a cap or expiration" not in checkout_script.lower()

# Checkout must accept the exact current published legal document versions.
terms_html = (ROOT / "terms.html").read_text(encoding="utf-8")
privacy_html = (ROOT / "privacy.html").read_text(encoding="utf-8")
assert 'const CHECKOUT_TERMS_VERSION="2026-12-07.1"' in worker
assert 'const CHECKOUT_PRIVACY_VERSION="2026-12-04.1"' in worker
assert "2026-12-07.1" in terms_html
assert "2026-12-04.1" in privacy_html
assert "content.includes(CHECKOUT_TERMS_VERSION)" in worker
pricing_html = (ROOT / "pricing.html").read_text(encoding="utf-8")
assert "Purchased Minute Vault credits expire 12 months after purchase" in pricing_html
assert "six months: $495" not in pricing_html.lower()
assert "12 months: $990" not in pricing_html.lower()
assert "six_month" not in checkout_html and "annual" not in checkout_html
assert "content.includes(CHECKOUT_PRIVACY_VERSION)" in worker
