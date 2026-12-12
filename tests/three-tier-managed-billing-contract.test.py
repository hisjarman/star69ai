from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
migration = (ROOT / "cloudflare/migrations/20261207_three_plan_deferred_go_live_billing.sql").read_text(encoding="utf-8")
plan_change_migration = (ROOT / "cloudflare/migrations/20261207_membership_plan_change_catalog.sql").read_text(encoding="utf-8")
pricing = (ROOT / "pricing.html").read_text(encoding="utf-8")
portal = (ROOT / "client/index.html").read_text(encoding="utf-8")
portal_js = (ROOT / "client/client.js").read_text(encoding="utf-8")
admin = (ROOT / "admin/admin.js").read_text(encoding="utf-8")
admin_html = (ROOT / "admin/index.html").read_text(encoding="utf-8")

# Public four-plan offer and the founder-approved amounts/minutes.
for expected in ['Apollo', '$69', '200', 'Solaris', '$99', '400', 'Atlas', '$269', '1,200', 'Olympus', '$369', '2,000']:
    assert expected.lower() in pricing.lower(), f"Public pricing missing {expected}"
four_plan_migration = (ROOT / "cloudflare/migrations/20261211_four_membership_catalog_alignment.sql").read_text(encoding="utf-8")
apollo_price_migration = (ROOT / "cloudflare/migrations/20261211_apollo_price_correction.sql").read_text(encoding="utf-8")
upper_tier_price_migration = (ROOT / "cloudflare/migrations/20261211_upper_tier_price_correction.sql").read_text(encoding="utf-8")
for key, amount, minutes in [
    ('membership_apollo', 4900, 200),
    ('membership_starter', 9900, 400),
    ('membership_growth', 24900, 1000),
    ('membership_scale', 49900, 2000),
]:
    assert key in four_plan_migration and str(amount) in four_plan_migration and str(minutes) in four_plan_migration
assert "amount_cents=6900" in apollo_price_migration
assert "amount_cents=26900" in upper_tier_price_migration
assert "amount_cents=36900" in upper_tier_price_migration
assert "'membership_standard'" in migration and "status='retired',is_public=0" in migration
assert "stripe_price_id=NULL" in migration
assert '"legacy_stripe_price_id":"price_1UiOscHY3UnchZwdx5vDRrPU"' in migration
assert "price_1Uk5YGHY3UnchZwdaKVNKOKO" in migration
assert "price_1Uk5YIHY3UnchZwd8EWmArbf" in migration
assert "price_1Uk5YKHY3UnchZwdnWOzA1nO" in migration
assert "price_1Uk5Y2HY3UnchZwdvrpdHZI2" in migration

# Historical fixed-bundle migration is superseded by membership-rate top-ups with no bonus.
topup_migration = (ROOT / "cloudflare/migrations/20261212_atlas_minutes_and_membership_rate_topups.sql").read_text(encoding="utf-8")
assert "custom_minutes" in migration and '"price_per_minute_cents":33' in migration
assert "membership_effective_rate" in topup_migration
assert "minutes_granted=1200" in topup_migration
assert "bonus_minutes',0" in topup_migration
assert "Math.round(baseBundleMinutes*Number(topupMembership.amount_cents)/Number(topupMembership.minutes_granted))" in worker
assert "bonusBundleMinutes=0" in worker
assert 'price_data][unit_amount]' in worker
assert "unitRateNumeratorCents" in worker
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
assert "purchased extra minutes never expire" in pricing.lower()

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
assert "purchasedCreditsNeverExpire:true" in freeze
assert "forfeitedSeconds:0,balancePreserved:true" in freeze
assert "expires_at=" not in freeze
assert "status='canceled'" in freeze and "calls_enabled=0" in freeze

# Automatic saved-payment top-ups remain fail-closed until PayPal Vault is ready.
assert 'reason:"automatic_topups_not_offered"' in worker
assert "monthly_limit_cents" in worker
assert "default_payment_method" in worker
assert "idempotencyKey" in worker

# Admin has an explicit guarded LIVE action; portal exposes the updated pricing controls.
assert 'id="ws-go-live"' in admin_html
assert "Mark LIVE" in admin
assert "/go-live" in admin
for label in ["Apollo · Launch", "Solaris · Growth", "Atlas · Scale", "Olympus · Enterprise"]:
    assert label in admin_html or label in admin
assert "Top-Up Calculator" in portal or "top-up" in portal.lower()
assert "purchased minutes" in portal.lower()
assert "custom_minutes" in portal_js or "membership_growth" in portal_js

print("PASS: four-tier pricing, membership-rate minute top-ups, no-expiry purchased credits, deferred go-live billing, cancellation freeze, disabled auto-top-up, and admin/client UI contracts.")
