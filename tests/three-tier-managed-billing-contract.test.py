from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
migration = (ROOT / "cloudflare/migrations/20261207_three_plan_deferred_go_live_billing.sql").read_text(encoding="utf-8")
beginner_migration = (ROOT / "cloudflare/migrations/20261209_beginner_membership_49_200.sql").read_text(encoding="utf-8")
brand_migration = (ROOT / "cloudflare/migrations/20261209_membership_brand_names.sql").read_text(encoding="utf-8")
plan_change_migration = (ROOT / "cloudflare/migrations/20261207_membership_plan_change_catalog.sql").read_text(encoding="utf-8")
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
portal = (ROOT / "client/index.html").read_text(encoding="utf-8")
portal_js = (ROOT / "client/client.js").read_text(encoding="utf-8")
admin = (ROOT / "admin/admin.js").read_text(encoding="utf-8")
admin_html = (ROOT / "admin/index.html").read_text(encoding="utf-8")

# Public four-plan offer and legacy Stripe catalog amounts; Apollo Launch is PayPal-only.
assert "membership_beginner" in beginner_migration and "4900" in beginner_migration and "200" in beginner_migration
assert "stripe_product_id=NULL" in beginner_migration and "stripe_price_id=NULL" in beginner_migration
assert '"payment_provider":"paypal"' in beginner_migration
for expected in ['Apollo', '$49', '200', 'Solaris', '$99', '400', 'Atlas', '$249', '1,000', 'Olympus', '$499', '2,000', '$0.33']:
    assert expected.lower() in pricing.lower(), f"Public pricing missing {expected}"
for name, key in [("Solaris · Growth", "membership_starter"), ("Atlas · Scale", "membership_growth"), ("Olympus · Enterprise", "membership_scale")]:
    assert name in brand_migration and key in brand_migration, f"catalog label migration missing {name}"
assert "Apollo Launch" in beginner_migration
assert '"plan":"Apollo","tier":"Launch"' in beginner_migration
assert 'beginner:{name:"Apollo",tier:"Launch",price:49,minutes:200' in worker
assert 'starter:{name:"Solaris",tier:"Growth",price:99,minutes:400' in worker
assert 'growth:{name:"Atlas",tier:"Scale",price:249,minutes:1000' in worker
assert 'pro:{name:"Olympus",tier:"Enterprise",price:499,minutes:2000' in worker
for key, amount, minutes in [
    ('membership_starter', 9900, 400),
    ('membership_growth', 24900, 1000),
    ('membership_scale', 49900, 2000),
]:
    assert key in migration and str(amount) in migration and str(minutes) in migration
assert "'membership_standard'" in migration and "status='retired',is_public=0" in migration
assert "stripe_price_id=NULL" in migration
assert '"legacy_stripe_price_id":"price_1UiOscHY3UnchZwdx5vDRrPU"' in migration
assert "price_1Uk5YGHY3UnchZwdaKVNKOKO" in migration
assert "price_1Uk5YIHY3UnchZwd8EWmArbf" in migration
assert "price_1Uk5YKHY3UnchZwdnWOzA1nO" in migration
assert "price_1Uk5Y2HY3UnchZwdvrpdHZI2" in migration

# Per-minute top-up pricing is $0.33, with a 10% bonus only above 600.
assert "baseMinutes*33" in worker
assert "baseMinutes>600?Math.floor(baseMinutes*0.10):0" in worker
assert "requestedBundleMinutes>0?baseBundleMinutes*Number(bundle.amount_cents||0)" in worker
assert "custom_minutes" in migration and '"price_per_minute_cents":33' in migration
assert "setup_fee_paid" in migration
assert 'id="cc-custom-topup-minutes"' in portal
assert "bundleMinutes:chosenCustomMinutes||0" in portal_js
assert "5,000-minute account capacity" in portal_js
assert '"bonus_threshold_minutes":600' in migration
assert "bundleMinutes" in worker and "custom_topup_minutes_must_be_positive_safe_integer" in worker

# New monthly allowance resets are period-ledger based and not carried forward.
assert "expireCustomerControlledIncludedPeriods" in worker
assert "grantCustomerControlledIncludedAllowance" in worker
assert "includedAvailableSeconds" in worker
assert "monthly minutes reset at renewal; no rollover" in pricing.lower()
assert "purchased and bonus minutes never expire" in pricing.lower()

# Managed onboarding: first billing period is deferred until the admin marks LIVE.
for column in ["account_lifecycle_status", "went_live_at", "billing_clock_started_at"]:
    assert column in migration
assert "deferred_billing_start" in worker
assert "trialEndEpoch=nowEpoch+30*86400" in worker
assert 'path.match(/^\\/api\\/admin\\/customers\\/([a-f0-9-]{36})\\/go-live$/i)' in worker
assert "active_receptionist_and_assigned_phone_required_before_go_live" in worker
assert "subscription_not_ready_for_go_live" in worker
assert "billing_clock_started_at" in worker
assert "async function runDailyBillingExpiry" in worker
assert "async scheduled(_controller,env,ctx)" in worker
assert "expireCustomerControlledBundles(env,customerId)" in worker
deploy_workflow = (ROOT / ".github/workflows/deploy-cloudflare-worker.yml").read_text(encoding="utf-8")
assert '"cron":"17 6 * * *"' in deploy_workflow

# Stripe portal plan changes use one product per monthly price and the webhook syncs
# the selected price into the membership record and included-minute allowance.
assert "prod_Vle8NqZr6aV1Lc" in plan_change_migration
assert "prod_Vle8QIqwcFEx4Y" in plan_change_migration
assert "price_1Uk6qWHY3UnchZwdxQYqvMEU" in plan_change_migration
assert "price_1Uk6qZHY3UnchZwd8rla5QqS" in plan_change_migration
assert "currentPriceCatalog" in worker
assert "plan_upgrade_grant" in worker
assert "stripe-plan-upgrade:" in worker
assert "grantCustomerControlledIncludedAllowance(env,await customerControlledBillingProfile(env,cid))" in worker

# Cancellation preserves/freeze credits without changing the original expiry.
freeze_start = worker.index("async function forfeitCustomerControlledBalance(")
freeze_end = worker.index("async function customerFor(", freeze_start)
freeze = worker[freeze_start:freeze_end]
assert "purchasedMinuteBalanceFrozen:true" in freeze
assert "originalExpiryPreserved:true" in freeze
assert "forfeitedSeconds:0,balancePreserved:true" in freeze
assert "expires_at=" not in freeze
assert "status='canceled'" in freeze and "calls_enabled=0" in freeze

# Auto-recharge uses the same $0.33 rate and existing monthly cap / saved-card protections.
assert "amountCents=baseMinutes*33" in worker
assert "monthly_limit_cents" in worker
assert "default_payment_method" in worker
assert "payment_intent.succeeded" in worker
assert "idempotencyKey" in worker

# Admin has an explicit guarded LIVE action; portal exposes the updated pricing controls.
assert 'id="ws-go-live"' in admin_html
assert "Mark LIVE" in admin
assert "/go-live" in admin
for label in ["Atlas", "Apollo", "Solaris", "Olympus"]:
    assert label in admin_html or label in admin
assert "Top-Up Calculator" in portal or "top-up" in portal.lower()
assert "minute vault" in portal.lower()
assert "custom_minutes" in portal_js or "membership_growth" in portal_js

print("PASS: four-tier branded membership pricing, $0.33 custom Minute Vault, 10% bulk bonus, deferred go-live billing, cancellation freeze, auto-recharge, and admin/client UI contracts.")
