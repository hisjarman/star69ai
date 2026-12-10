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
    "async function createCustomerControlledCheckout(",
    "async function createCustomerControlledAddonCheckout(",
):
    section = worker[worker.index(signature):]
    assert "rejectNewStripeBilling();" in section[:section.index("\n}")]
paypal_start = worker.index("async function createPublicPaypalOrder(")
assert 'throw Error("paypal_membership_checkout_retired_stripe_checkout_not_yet_enabled")' in worker[paypal_start:paypal_start + 300]
assert "stripe is the intended customer billing processor" in terms
assert "stripe checkout is not yet enabled" in faq or "stripe checkout" in faq

print("PASS: Stripe is selected but fail-closed; new PayPal setup-fee checkout is retired; no new payment flow is enabled.")
