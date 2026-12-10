#!/usr/bin/env python3
"""New customer billing selects Stripe but fails closed until active-day billing is implemented."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
terms = (ROOT / "terms.html").read_text(encoding="utf-8").lower()
faq = (ROOT / "faq.html").read_text(encoding="utf-8").lower()

assert "async function createPublicStripeSession(" in worker
assert "async function createPublicPaypalOrder(" in worker
assert 'function rejectNewStripeBilling(){throw Error("stripe_active_day_membership_billing_not_ready")}' in worker

for signature in (
    "async function createCheckout(",
    "async function createPublicStripeSession(",
    "async function createCustomerControlledCheckout(",
    "async function createCustomerControlledAddonCheckout(",
):
    section = worker[worker.index(signature):]
    assert "rejectNewStripeBilling();" in section[:section.index("\n}")], signature

for signature in (
    "async function createPublicPaypalOrder(",
    "async function createCustomerSetupFeeOrder(",
    "async function captureCustomerSetupFeeOrder(",
):
    section = worker[worker.index(signature):]
    assert 'throw Error("paypal_new_customer_billing_retired_use_stripe_when_ready")' in section[:section.index("\n}")], signature

capture_section = worker[worker.index("async function capturePublicSetup("):]
assert 'throw Error("stripe_active_day_membership_billing_not_ready")' in capture_section[:capture_section.index("\n}")], "public setup capture remains fail-closed"

assert "async function stripeWebhook(" in worker
assert 'path==="/webhooks/stripe"' in worker
assert "stripe checkout is not yet released" in terms
assert "stripe checkout is not yet available" in faq
assert "paypal-only" not in terms and "paypal-only" not in faq

print("PASS: Stripe is selected but all new checkout stays fail-closed pending active-day billing; PayPal new-order/capture paths are disabled; Stripe webhook receiver remains.")
