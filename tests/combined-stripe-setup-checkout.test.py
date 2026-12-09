#!/usr/bin/env python3
"""New billing is PayPal-only; retained Stripe paths cannot create new charges."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
worker = (ROOT / "cloudflare/platform-worker.js").read_text(encoding="utf-8")
terms = (ROOT / "terms.html").read_text(encoding="utf-8").lower()
faq = (ROOT / "faq.html").read_text(encoding="utf-8").lower()

assert "async function createPublicStripeSession(" in worker
assert "async function createPublicPaypalOrder(" in worker
assert 'function rejectNewStripeBilling(){throw Error("paypal_membership_billing_not_ready")}' in worker
for signature in (
    "async function createCheckout(",
    "async function createPublicStripeSession(",
    "async function createCustomerControlledAddonCheckout(",
):
    section = worker[worker.index(signature):]
    assert "rejectNewStripeBilling();" in section[:section.index("\n}")], signature
customer_checkout = worker[worker.index("async function createCustomerControlledCheckout("):worker.index("async function createCustomerControlledAddonCheckout(")]
assert "paypal" in customer_checkout.lower() and "stripe" not in customer_checkout.lower()
assert "async function stripeWebhook(" in worker
assert 'path==="/webhooks/stripe"' in worker
assert "paypal-only checkout is currently unavailable" in terms
assert "paypal-only payment checkout is not currently available" in faq

print("PASS: new Stripe checkout is blocked; historical Stripe webhooks remain; PayPal checkout is not falsely presented as available.")
