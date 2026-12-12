#!/usr/bin/env python3
"""Stripe is the intended processor but remains closed pending complete acceptance testing."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
terms = (ROOT / "terms.html").read_text(encoding="utf-8").lower()
faq = (ROOT / "faq.html").read_text(encoding="utf-8").lower()

assert "async function createPublicStripeSession(" in worker
assert "async function createPublicPaypalOrder(" in worker
assert 'function rejectNewStripeBilling(){throw Error("stripe_membership_billing_not_ready")}' in worker
for signature in (
    "async function createCheckout(",
    "async function createPublicStripeSession(",
):
    section = worker[worker.index(signature):]
    assert "rejectNewStripeBilling();" in section[:section.index("\n}")]

# New customer-controlled Stripe flows may run only after explicit launch approval,
# tax setup, customer consent, and live catalog price verification.
for signature in (
    "async function createCustomerControlledCheckout(",
    "async function createCustomerControlledAddonCheckout(",
):
    section = worker[worker.index(signature):]
    section = section[:section.index("\n}")]
    assert "customerControlledCheckoutReady(env)" in section
    assert "billing_consent_required" in section or "recurring_addon_consent_required" in section
paypal_start = worker.index("async function createPublicPaypalOrder(")
assert 'throw Error("paypal_membership_checkout_retired_stripe_checkout_not_yet_enabled")' in worker[paypal_start:paypal_start + 300]
# Customer portal and API share one readiness contract; no hidden checkout bypass.
client = (ROOT / "client/client.js").read_text(encoding="utf-8")
assert 'const customerControlledCheckoutReady=env=>customerControlledBillingEnabled(env)&&env.CUSTOMER_CONTROLLED_TAX_CONFIGURED==="true"&&env.CUSTOMER_CONTROLLED_STRIPE_CATALOG_VERIFIED==="true"&&env.CUSTOMER_CONTROLLED_STRIPE_WEBHOOK_ACCEPTED==="true"&&!!env.STRIPE_SECRET_KEY&&!!env.STRIPE_WEBHOOK_SECRET;' in worker
assert "const checkoutReady=data.checkoutReady===true" in client
assert "purchasePanel.hidden=!checkoutReady" in client
assert "customTopupField.hidden=!checkoutReady" in client
assert "checkoutButton.disabled=!checkoutReady" in client
assert "stripe is the intended customer billing processor" in terms
assert "stripe checkout is not yet enabled" in faq or "stripe checkout" in faq

print("PASS: legacy Stripe/PayPal paths stay retired; customer-controlled Stripe checkout requires launch approval, tax readiness, consent and verified catalog prices.")
